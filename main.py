"""
Maths Heist: The Vault of Lollies
Main Entry Point and Game State Coordinator
"""

import asyncio
import random
import sys
import time

import pygame

from audio import SoundManager
from browser_bridge import (
    check_browser_focus_lost,
    detect_class_id,
    get_claimed_state,
    init_asset_bridge,
    init_firebase_auth,
    init_focus_tracker,
    is_browser_window_maximised,
    pop_claim_result,
    pop_kicked_flag,
    reset_focus_latch,
    send_telemetry,
    start_slot_claim,
)
from config import (
    FPS,
    SIN_BIN_TIERS,
    TILE_SIZE,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    get_class_config,
    load_students_json,
    log_diag,
)
from door import Door
from environment import World
from question_generators import REGISTRY
from questions import check_answer, load_questions_for_class, parameterise_question
from ui import UIManager

#auto_open_for_testing = False
auto_open_for_testing = ("--debug" in sys.argv) and (sys.platform != "emscripten")

def _extract_str_set(snapshot, key):
    raw = snapshot.get(key) if isinstance(snapshot, dict) else None
    if isinstance(raw, list):
        return {str(v) for v in raw if v is not None}
    if isinstance(raw, dict):
        return {str(v) for v in raw.values() if v is not None}
    return set()

class Game:
    def __init__(self, class_id="DEFAULT"):
        self.class_id = class_id

        # Pre-initialise mixer for crisp low-latency 1990s retro audio
        buf_size = 2048 if sys.platform == "emscripten" else 512
        pygame.mixer.pre_init(44100, -16, 1, buf_size)
        pygame.init()
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
        except pygame.error as e:
            log_diag("WARN", f"Audio mixer deferred at startup: {e}")

        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Maths Heist: The MCE Lolly Vault")
        self.clock = pygame.time.Clock()

        self.class_config = get_class_config(self.class_id)
        print(f"[INIT] Active Class Config: {self.class_config}")

        self.sound = SoundManager()
        self.ui = UIManager()
        self.world = World()
        self.questions = load_questions_for_class(self.class_config)
        self.all_student_names = load_students_json(
            self.class_config.get("students_file", "students.json")
        )

        self.camera_offset = [0, 0]
        self.player_id = 0
        self.hero_name = ""
        self.npc_names = []

        self.notification = ""
        self.notification_timer = 0.0
        self.door_popup = None
        self.last_locked_door_char = None

        # Sin-Bin / Focus-Loss Anti-AI State
        self.sin_bin_offences = 0
        self.sin_bin_end_time = 0.0
        self.sin_bin_duration = 0
        self.sin_bin_reason = ""
        self.focus_guard_until = 0.0
        self.focus_guard_item = None

        # Checkpoint Persistence State
        self.opened_doors = set()
        self.solved_chests = set()
        self.rescued_npcs = set()

        # State Machine
        self.state = "name_selection"
        self.victory_type = "jelly_snakes"
        self.current_interactable = None
        self.user_text = ""
        self.menu_index = 0

        # Auth & Slot-Locking State
        self.claimed_players = {}
        self.my_uid = ""
        self.claim_pending = False
        self.claim_target_idx = None
        self.claim_error = ""
        self.last_claimed_poll = 0.0
        self.resume_snapshot = None

        init_focus_tracker()
        init_firebase_auth(self.class_id)
        init_asset_bridge()


    def set_notification(self, message, duration=3.0):
        self.notification = message
        self.notification_timer = time.time() + duration

    def _reset_run_state(self):
        self.opened_doors = set()
        self.solved_chests = set()
        self.rescued_npcs = set()
        self.sin_bin_offences = 0
        self.sin_bin_end_time = 0.0
        self.sin_bin_duration = 0
        self.sin_bin_reason = ""
        self.focus_guard_until = 0.0
        self.focus_guard_item = None
        self.victory_type = "jelly_snakes"
        self.current_interactable = None
        self.user_text = ""

    def _send_telemetry(self):
        send_telemetry(
            self.class_id,
            self.player_id,
            self.world.player,
            self.state,
            victory_type=self.victory_type if self.state == "victory" else None,
            opened_doors=sorted(self.opened_doors),
            solved_chests=sorted(self.solved_chests),
            rescued_npcs=sorted(self.rescued_npcs),
            sin_bin_offences=self.sin_bin_offences,
            sin_bin_until=int(self.sin_bin_end_time),
        )

    def _show_door_locked_popup(self, door_item):
        door_char = getattr(door_item, "door_char", "?")
        item_name = getattr(door_item, "required_item", "Key")
        chest_id = getattr(door_item, "required_chest_id", "?")
        if self.last_locked_door_char != door_char:
            self.sound.play("door_locked")
            self.last_locked_door_char = door_char
        self.door_popup = {
            "door_char": door_char,
            "item_name": item_name,
            "chest_id": chest_id,
            "expires_at": time.time() + 2.5,
        }

    def _try_interact_with_item(self, item):
        """
        Attempts to open a question prompt for an adjacent Door or Chest.
        Returns ("locked" | "blocked" | "opened" | "none").
        """
        player = self.world.player
        if isinstance(item, Door) and not item.has_required_item(player.inventory):
            self._show_door_locked_popup(item)
            return "locked"
        if item.is_interactable():
            if not is_browser_window_maximised():
                msg = "Maximise your browser window (no split screen) to answer questions."
                if self.notification != msg or time.time() >= self.notification_timer:
                    self.sound.play("door_locked")
                self.set_notification(msg, duration=3.0)
                return "blocked"
            self.sound.play("prompt_open")
            reset_focus_latch()
            self.state = "question"
            self.current_interactable = item
            self.user_text = ""
            return "opened"
        return "none"

    def _is_focus_guarded(self):
        return self.state == "question" or (
            self.state == "playing" and time.time() < self.focus_guard_until
        )

    def _regenerate_or_swap_question(self, item):
        """
        Scrambles an interactable's question numbers when a student escapes,
        answers incorrectly, or loses focus. For static questions without a
        procedural generator, swaps the interactable to another question of
        similar point value from the active class pool.
        """
        if not item or not getattr(item, "question_data", None):
            return

        orig = item.question_data
        qid = orig.get("id", "")
        if qid in REGISTRY:
            orig_text = orig.get("question")
            new_q = parameterise_question(orig, force_regenerate=True)
            for _ in range(2):
                if new_q.get("question") != orig_text:
                    break
                new_q = parameterise_question(orig, force_regenerate=True)
            item.question_data = new_q
            return

        # Non-parameterised static question: swap to a different question of similar difficulty
        target_pts = orig.get("points", 100)
        candidates = [q for q in self.questions if q.get("id") != qid]
        if candidates:
            same_tier = [q for q in candidates if q.get("points", 100) == target_pts]
            pool = same_tier if same_tier else sorted(
                candidates, key=lambda q: abs(q.get("points", 100) - target_pts)
            )[:max(1, min(5, len(candidates)))]
            replacement = random.choice(pool)
            item.question_data = parameterise_question(dict(replacement), force_regenerate=False)
        else:
            item.question_data = parameterise_question(orig, force_regenerate=True)

    def _trigger_sin_bin(self, reason="Focus lost while viewing a question!"):
        tier_idx = min(self.sin_bin_offences, len(SIN_BIN_TIERS) - 1)
        penalty = SIN_BIN_TIERS[tier_idx]
        self.sin_bin_offences += 1
        self.sin_bin_duration = penalty
        self.sin_bin_end_time = int(time.time()) + int(penalty)
        self.sin_bin_reason = reason

        target_item = self.current_interactable or self.focus_guard_item
        self._regenerate_or_swap_question(target_item)

        self.sound.play("wrong_answer")
        self.user_text = ""
        self.current_interactable = None
        self.focus_guard_until = 0.0
        self.focus_guard_item = None
        self.state = "sin_bin"
        self._send_telemetry()

    def _start_game_for_slot(self, idx):
        snap = self.resume_snapshot
        self.resume_snapshot = None
        self._reset_run_state()

        self.player_id = idx
        self.hero_name = self.all_student_names[idx]
        self.npc_names = [
            n for i, n in enumerate(self.all_student_names) if i != idx
        ]
        random.shuffle(self.npc_names)

        saved_escaped = False
        saved_victory_type = "jelly_snakes"
        if snap:
            self.opened_doors = _extract_str_set(snap, "opened_doors")
            self.solved_chests = _extract_str_set(snap, "solved_chests")
            self.rescued_npcs = _extract_str_set(snap, "rescued_npcs")
            self.sin_bin_offences = int(snap.get("sin_bin_offences", 0) or 0)
            self.sin_bin_end_time = float(snap.get("sin_bin_until", 0) or 0)
            saved_escaped = bool(snap.get("escaped", False))
            saved_victory_type = snap.get("victory_type") or "jelly_snakes"

        audit_warning = self.world.load(
            self.hero_name,
            self.npc_names,
            self.questions,
            opened_doors=self.opened_doors,
            solved_chests=self.solved_chests,
            rescued_npcs=self.rescued_npcs,
        )
        if audit_warning:
            self.set_notification(audit_warning, duration=4.0)

        if snap and self.world.player:
            self.world.player.score = int(snap.get("score", 0) or 0)
            inv = snap.get("inventory", [])
            if isinstance(inv, list):
                self.world.player.inventory = [str(x) for x in inv if x is not None]

        if saved_escaped:
            self.victory_type = saved_victory_type
            self.state = "victory"
        elif self.sin_bin_end_time > time.time():
            self.sin_bin_reason = "Active sin-bin lockout resumed after reload."
            self.state = "sin_bin"
        else:
            self.state = "playing"

        self._send_telemetry()

    def _handle_name_selection_key(self, key):
        rows_step = self.ui.get_menu_rows_per_col(self.all_student_names)
        count = len(self.all_student_names)
        if key in (pygame.K_UP, pygame.K_w):
            self.sound.play("key_type")
            self.menu_index = (self.menu_index - 1) % count
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.sound.play("key_type")
            self.menu_index = (self.menu_index + 1) % count
        elif key in (pygame.K_LEFT, pygame.K_a):
            self.sound.play("key_type")
            self.menu_index = (self.menu_index - rows_step) % count
        elif key in (pygame.K_RIGHT, pygame.K_d):
            self.sound.play("key_type")
            self.menu_index = (self.menu_index + rows_step) % count
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            if self.claim_pending:
                return
            if sys.platform != "emscripten":
                self.sound.play("prompt_open")
                self._start_game_for_slot(self.menu_index)
                return

            self.my_uid, self.claimed_players = get_claimed_state(trigger_poll=False)
            claimed_info = self.claimed_players.get(self.menu_index)
            is_mine = bool(claimed_info and self.my_uid and claimed_info.get("owner_uid") == self.my_uid)

            if claimed_info and not is_mine:
                self.sound.play("door_locked")
                self.claim_error = "That student is already logged in! Ask your teacher if this is a mistake."
            else:
                self.sound.play("prompt_open")
                self.claim_error = ""
                self.claim_pending = True
                self.claim_target_idx = self.menu_index
                self.resume_snapshot = claimed_info if is_mine else None
                start_slot_claim(self.menu_index, is_resume=is_mine)


    def _handle_playing_key(self, key):
        if key == pygame.K_m:
            is_muted = self.sound.toggle_mute()
            self.set_notification("Audio Muted" if is_muted else "Audio Enabled", duration=1.5)
        elif key == pygame.K_SPACE:
            curr_level = self.world.current_level
            player = self.world.player
            if curr_level and player:
                touch_rect = player.rect.inflate(12, 12)
                for item in list(curr_level.interactables):
                    if touch_rect.colliderect(item.rect):
                        if self._try_interact_with_item(item) != "none":
                            break

    def _resolve_correct_answer(self, q_data):
        item = self.current_interactable
        player = self.world.player
        curr_level = self.world.current_level
        is_door = isinstance(item, Door)

        pts = q_data.get("points", 100 if is_door else 400)
        player.score = getattr(player, "score", 0) + pts

        if is_door:
            door_char = item.door_char
            req_item = item.required_item
            self.world.open_door(item, curr_level)
            door_key = getattr(
                item, "checkpoint_key",
                f"{curr_level.level_id}:{item.rect.x // TILE_SIZE}:{item.rect.y // TILE_SIZE}",
            )
            self.opened_doors.add(door_key)

            if req_item:
                if req_item in player.inventory:
                    player.inventory.remove(req_item)
                elif item.required_chest_id:
                    fallback_tag = f"Chest {item.required_chest_id}"
                    if fallback_tag in player.inventory:
                        player.inventory.remove(fallback_tag)
                self.set_notification(
                    f"Door {door_char} unlocked with {req_item} and opened! (+{pts} pts)", 3.0
                )
            else:
                self.set_notification(f"Door {door_char} unlocked and opened! (+{pts} pts)", 3.0)

            if door_char == "Z":
                self.sound.play("victory")
                self.state = "victory"
                self.victory_type = "jelly_snakes"
                self.notification = "Vault Door Z breached! You escaped with the bag of lollies!"
            elif door_char == "X":
                self.sound.play("victory")
                self.state = "victory"
                self.victory_type = "override_exit"
                self.notification = "Emergency Door X overridden! You escaped!"
            else:
                self.sound.play("door_open")
                self.state = "playing"
        else:
            treasure_name = item.name
            player.inventory.append(treasure_name)
            item.kill()
            chest_key = getattr(
                item, "checkpoint_key",
                f"{curr_level.level_id}:{item.rect.x // TILE_SIZE}:{item.rect.y // TILE_SIZE}",
            )
            self.solved_chests.add(chest_key)
            self.sound.play("chest_open")
            self.set_notification(
                f"Solved chest! {treasure_name} added to inventory! (+{pts} pts)", 3.5
            )
            self.state = "playing"
            self.world.reset_npc_replan_cooldowns()

        self.current_interactable = None
        self.focus_guard_until = 0.0
        self.focus_guard_item = None
        self._send_telemetry()

    def _handle_question_key(self, event):
        if auto_open_for_testing or event.key == pygame.K_RETURN:
            q_data = self.current_interactable.question_data
            if check_answer(self.user_text, q_data.get("accepted_answers", [])) or auto_open_for_testing:
                self._resolve_correct_answer(q_data)
            else:
                item = self.current_interactable
                self.sound.play("wrong_answer")
                penalty = item.apply_wrong_answer_penalty()
                self._regenerate_or_swap_question(item)
                self.focus_guard_until = time.time() + 10.0
                self.focus_guard_item = item
                self.set_notification(f"Incorrect answer! Lockout for {penalty} seconds.", 2.5)
                self.state = "playing"
                self.current_interactable = None
        elif event.key == pygame.K_BACKSPACE:
            self.sound.play("key_type")
            self.user_text = self.user_text[:-1]
        elif event.key == pygame.K_ESCAPE:
            item = self.current_interactable
            self.sound.play("cancel")
            item.apply_cooldown(1.2)
            self._regenerate_or_swap_question(item)
            self.focus_guard_until = time.time() + 10.0
            self.focus_guard_item = item
            self.state = "playing"
            self.current_interactable = None
        elif event.unicode and event.unicode.isprintable():
            self.sound.play("key_type")
            self.user_text += event.unicode

    def _check_focus_and_sin_bin(self):
        if self._is_focus_guarded():
            reason_suffix = (
                "immediately after closing a question!"
                if self.state != "question"
                else "during an active question!"
            )
            if sys.platform == "emscripten":
                if check_browser_focus_lost():
                    self._trigger_sin_bin(f"Browser tab switched or window lost focus {reason_suffix}")
            elif not pygame.key.get_focused():
                self._trigger_sin_bin(f"Game window lost focus {reason_suffix}")

        if self.state == "sin_bin" and time.time() >= self.sin_bin_end_time:
            self.state = "playing"
            self.set_notification(
                "Sin-bin lockout expired. Focus must remain inside the game window!", 3.0
            )
            self._send_telemetry()

    def _update_slot_session(self, now):
        if self.state == "name_selection" and sys.platform == "emscripten":
            if now - self.last_claimed_poll >= 2.0:
                self.last_claimed_poll = now
                self.my_uid, self.claimed_players = get_claimed_state(trigger_poll=True)
            if self.claim_pending:
                res = pop_claim_result()
                if res == "OK":
                    self.claim_pending = False
                    self.claim_error = ""
                    self._start_game_for_slot(self.claim_target_idx)
                elif res == "DENIED":
                    self.claim_pending = False
                    self.resume_snapshot = None
                    self.sound.play("door_locked")
                    self.claim_error = "Slot already taken (or you already claimed another name). Ask your teacher to reset."
                    self.my_uid, self.claimed_players = get_claimed_state(trigger_poll=True)
                elif res == "ERROR":
                    self.claim_pending = False
                    self.resume_snapshot = None
                    self.sound.play("door_locked")
                    self.claim_error = "Network error verifying slot. Please try again."
        elif self.state in ("playing", "question", "sin_bin", "victory") and pop_kicked_flag():
            self._reset_run_state()
            self.state = "name_selection"
            self.claim_error = "Your slot was reset by your teacher. Please select your name again."
            self.my_uid, self.claimed_players = get_claimed_state(trigger_poll=True)

    def _update_npcs(self):
        player = self.world.player
        if not (self.state in ("playing", "sin_bin") and self.world.current_level and player):
            return
        score_changed = False
        for npc in self.world.npcs:
            if npc.update_npc_multilevel(self.world) and npc.name not in self.rescued_npcs:
                self.rescued_npcs.add(npc.name)
                player.score += 100
                self.set_notification(f"{npc.name} reached the school gate! (+100 pts)", 3.0)
                score_changed = True
        if score_changed:
            self._send_telemetry()

    def _update_playing(self, keys):
        curr_level = self.world.current_level
        player = self.world.player
        if not (self.state == "playing" and curr_level and player):
            return

        player.update(keys, curr_level.get_solid_objects())
        player.clear_arrival_stairway_if_left()

        player_grid = (player.rect.centerx // TILE_SIZE, player.rect.centery // TILE_SIZE)
        if player_grid in curr_level.stairway_tiles and player.arrival_stairway_tile is None:
            dest_info = self.world.stairway_endpoints.get(
                (player.level_id, player_grid[0], player_grid[1])
            )
            if dest_info:
                (dest_lvl, dest_c, dest_r), ch = dest_info
                player.teleport_to_stairway(dest_lvl, dest_c, dest_r, ch)
                self.world.enter_level(dest_lvl)
                self.sound.play("footstep")
                self.set_notification(f"Traversed stairs '{ch}' to Level {dest_lvl}!", 2.0)
                curr_level = self.world.current_level

        touch_rect = player.rect.inflate(12, 12)
        touching_locked_door = False
        for item in list(curr_level.interactables):
            if touch_rect.colliderect(item.rect):
                outcome = self._try_interact_with_item(item)
                if outcome == "locked":
                    touching_locked_door = True
                elif outcome in ("opened", "blocked"):
                    break

        if not touching_locked_door:
            self.last_locked_door_char = None

    def _render(self):
        if self.world.player:
            self.camera_offset[0] = self.world.player.rect.centerx - WINDOW_WIDTH // 2
            self.camera_offset[1] = self.world.player.rect.centery - WINDOW_HEIGHT // 2

        self.screen.fill((15, 18, 24))

        if self.state == "name_selection":
            self.ui.draw_name_selection(
                self.screen, self.class_config, self.all_student_names, self.menu_index,
                claimed_players=self.claimed_players,
                my_uid=self.my_uid,
                claim_pending=self.claim_pending,
                claim_error=self.claim_error,
            )
        elif self.world.current_level:
            self.world.draw(self.screen, self.camera_offset)
            self.ui.draw(
                self.screen, self.world.player, self.sound,
                self.notification, self.notification_timer,
            )
            self.ui.draw_door_popup(self.screen, self.door_popup)

        if self.state == "question":
            self.ui.draw_question_overlay(self.screen, self.current_interactable, self.user_text)
        elif self.state == "sin_bin":
            self.ui.draw_sin_bin_overlay(
                self.screen, self.sin_bin_offences, self.sin_bin_reason, self.sin_bin_end_time
            )
        elif self.state == "victory":
            self.ui.draw_victory_screen(self.screen, self.world.player, victory_type=self.victory_type)

        pygame.display.flip()

    async def run(self):
        running = True
        focus_lost_event = getattr(pygame, "WINDOWFOCUSLOST", None)
        last_frame_time = time.time()

        while running:
            now = time.time()
            if self._is_focus_guarded() and now - last_frame_time > 1.5:
                self._trigger_sin_bin("Game loop paused or tab backgrounded!")
            last_frame_time = now

            keys = pygame.key.get_pressed()
            self._check_focus_and_sin_bin()
            self._update_slot_session(now)
            self.world.poll_loaded_bg_images()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    continue

                if self._is_focus_guarded():
                    if (focus_lost_event and event.type == focus_lost_event) or (
                        event.type == pygame.ACTIVEEVENT
                        and getattr(event, "gain", 1) == 0
                        and getattr(event, "state", 0) & 2
                    ):
                        self._trigger_sin_bin("Game window lost focus during an active question!")
                        continue

                if self.state == "name_selection":
                    if event.type == pygame.KEYDOWN:
                        self._handle_name_selection_key(event.key)
                elif self.state == "victory":
                    # Keep the victory screen displayed indefinitely
                    pass
                elif self.state == "playing":
                    if event.type == pygame.KEYDOWN:
                        self._handle_playing_key(event.key)
                elif self.state == "question":
                    if event.type == pygame.KEYDOWN or auto_open_for_testing:
                        self._handle_question_key(event)

            self._update_npcs()
            self._update_playing(keys)
            self._render()

            self.clock.tick(FPS)
            await asyncio.sleep(0)

        pygame.quit()
        sys.exit()


async def main():
    try:
        active_class_id = detect_class_id()
        game = Game(class_id=active_class_id)
        await game.run()
    except Exception as e:
        import traceback
        log_diag("CRITICAL", f"Unhandled crash in main(): {e}\n{traceback.format_exc()}")


if __name__ == "__main__":
    asyncio.run(main())

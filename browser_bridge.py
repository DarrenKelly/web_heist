"""
Browser / Emscripten Interop, Focus-Loss Anti-AI Tracking, and Firebase Telemetry
"""

import base64
import json
import platform
import random
import sys
import time
import urllib.parse

from config import FIREBASE_URL, FIREBASE_WEB_API_KEY, log_diag

_FOCUS_TOKEN = ""


def detect_class_id():
    """
    Detects class_id from browser URL query string (?class=7MAT1) when running
    under Pygbag/Emscripten (also styling Pygbag HTML prompts), or from CLI
    arguments when running locally.
    """
    class_id = "DEFAULT"
    if sys.platform == "emscripten":
        try:
            platform.window.eval("""
                var style = document.createElement('style');
                style.innerHTML = 'div, span, #status, #box { color: white !important; text-shadow: 1px 1px 2px black !important; }';
                document.head.appendChild(style);
            """)
            url = platform.window.location.href
            parsed = urllib.parse.urlparse(url)
            params = urllib.parse.parse_qs(parsed.query)
            class_id = params.get("class", ["DEFAULT"])[0]
        except Exception as e:
            log_diag("WARN", f"Error reading URL parameters or setting styles: {e}")
    elif len(sys.argv) > 1:
        class_id = sys.argv[1]
    return class_id


def init_firebase_auth(class_id):
    """Installs the JS bridge for Firebase Anonymous Auth, slot claiming, and telemetry."""
    if sys.platform != "emscripten":
        return
    if not FIREBASE_URL or not FIREBASE_WEB_API_KEY or "PASTE_YOUR" in FIREBASE_WEB_API_KEY:
        log_diag("WARN", "FIREBASE_WEB_API_KEY not configured; telemetry auth disabled.")
        return

    safe_class = urllib.parse.quote(str(class_id).strip().upper())
    js_code = r"""
    (function() {
        if (window.__heistAuth) return;
        const API_KEY = "__API_KEY__";
        const FB_URL = "__FB_URL__".replace(/\/+$/, "");
        const CLASS_ID = "__CLASS_ID__";
        const STORAGE_KEY = "heist_anon_auth_v1";

        const state = {
            uid: "",
            idToken: "",
            refreshToken: "",
            expiresAt: 0,
            claimedJson: "{}",
            claimResult: "",
            kicked: false,
            _signingIn: null
        };

        function loadCached() {
            try {
                const raw = localStorage.getItem(STORAGE_KEY);
                if (!raw) return;
                const parsed = JSON.parse(raw);
                if (parsed.uid && parsed.refreshToken) {
                    state.uid = parsed.uid;
                    state.idToken = parsed.idToken || "";
                    state.refreshToken = parsed.refreshToken;
                    state.expiresAt = parsed.expiresAt || 0;
                }
            } catch (e) {}
        }

        function saveCached() {
            try {
                localStorage.setItem(STORAGE_KEY, JSON.stringify({
                    uid: state.uid,
                    idToken: state.idToken,
                    refreshToken: state.refreshToken,
                    expiresAt: state.expiresAt
                }));
            } catch (e) {}
        }

        async function ensureSignedIn() {
            const now = Date.now();
            if (state.idToken && now < state.expiresAt - 60000) return true;
            if (state._signingIn) return state._signingIn;

            state._signingIn = (async () => {
                try {
                    if (state.refreshToken) {
                        const r = await fetch("https://securetoken.googleapis.com/v1/token?key=" + API_KEY, {
                            method: "POST",
                            headers: { "Content-Type": "application/x-www-form-urlencoded" },
                            body: "grant_type=refresh_token&refresh_token=" + encodeURIComponent(state.refreshToken)
                        });
                        if (r.ok) {
                            const d = await r.json();
                            state.uid = d.user_id;
                            state.idToken = d.id_token;
                            state.refreshToken = d.refresh_token;
                            state.expiresAt = Date.now() + (parseInt(d.expires_in, 10) || 3600) * 1000;
                            saveCached();
                            return true;
                        }
                    }
                    const r = await fetch("https://identitytoolkit.googleapis.com/v1/accounts:signUp?key=" + API_KEY, {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ returnSecureToken: true })
                    });
                    if (!r.ok) return false;
                    const d = await r.json();
                    state.uid = d.localId;
                    state.idToken = d.idToken;
                    state.refreshToken = d.refreshToken;
                    state.expiresAt = Date.now() + (parseInt(d.expiresIn, 10) || 3600) * 1000;
                    saveCached();
                    return true;
                } catch (e) {
                    console.warn("Auth error:", e);
                    return false;
                } finally {
                    state._signingIn = null;
                }
            })();
            return state._signingIn;
        }

        async function pollClaimed() {
            try {
                const r = await fetch(`${FB_URL}/classes/${CLASS_ID}/players.json`);
                if (r.ok) {
                    const data = await r.json();
                    const map = {};
                    if (Array.isArray(data)) {
                        data.forEach((v, i) => { if (v) map[String(i)] = v; });
                    } else if (data && typeof data === "object") {
                        Object.keys(data).forEach(k => { if (data[k]) map[k] = data[k]; });
                    }
                    state.claimedJson = JSON.stringify(map);
                }
            } catch (e) {}
        }

        async function claimSlot(playerId, isResume) {
            state.claimResult = "";
            const ok = await ensureSignedIn();
            if (!ok) {
                state.claimResult = "ERROR";
                return;
            }
            if (isResume) {
                state.claimResult = "OK";
                return;
            }
            const body = {};
            body["players/" + playerId] = {
                id: playerId,
                owner_uid: state.uid,
                score: 0,
                inventory: [],
                sin_binned: false,
                escaped: false,
                updated_at: Math.floor(Date.now() / 1000)
            };
            body["claimed_by/" + state.uid] = String(playerId);

            try {
                const r = await fetch(`${FB_URL}/classes/${CLASS_ID}.json?auth=${state.idToken}`, {
                    method: "PATCH",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(body)
                });
                if (r.ok) {
                    state.claimResult = "OK";
                } else {
                    await pollClaimed();
                    state.claimResult = "DENIED";
                }
            } catch (e) {
                state.claimResult = "ERROR";
            }
        }

        async function sendTelemetry(playerId, payload) {
            const ok = await ensureSignedIn();
            if (!ok) return;
            payload.owner_uid = state.uid;
            try {
                const r = await fetch(`${FB_URL}/classes/${CLASS_ID}/players/${playerId}.json?auth=${state.idToken}`, {
                    method: "PUT",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(payload)
                });
                if (r.status === 401 || r.status === 403) {
                    state.kicked = true;
                }
            } catch (e) {
                console.warn("Telemetry error:", e);
            }
        }

        loadCached();
        ensureSignedIn().then(() => pollClaimed());

        window.__heistAuth = {
            getUid: () => state.uid || "",
            getClaimedJson: () => state.claimedJson || "{}",
            pollClaimed,
            claimSlot,
            popClaimResult: () => { const r = state.claimResult; state.claimResult = ""; return r; },
            popKicked: () => { const k = state.kicked; state.kicked = false; return k ? "1" : "0"; },
            sendTelemetry
        };
    })();
    """.replace("__API_KEY__", FIREBASE_WEB_API_KEY) \
       .replace("__FB_URL__", FIREBASE_URL) \
       .replace("__CLASS_ID__", safe_class)

    try:
        platform.window.eval(js_code)
    except Exception as e:
        log_diag("WARN", f"Could not install Firebase Auth bridge: {e}")


def get_claimed_state(trigger_poll=False):
    """Returns (my_uid, claimed_players_dict) from the JS bridge."""
    if sys.platform != "emscripten":
        return "", {}
    try:
        uid = str(platform.window.eval("window.__heistAuth ? window.__heistAuth.getUid() : ''"))
        raw = str(platform.window.eval("window.__heistAuth ? window.__heistAuth.getClaimedJson() : '{}'"))
        parsed = json.loads(raw)
        claimed = {int(k): v for k, v in parsed.items() if str(k).isdigit() and isinstance(v, dict)}
        if trigger_poll:
            platform.window.eval("window.__heistAuth && window.__heistAuth.pollClaimed();")
        return uid, claimed
    except Exception as e:
        log_diag("WARN", f"Error syncing claimed slots: {e}")
        return "", {}


def start_slot_claim(player_id, is_resume=False):
    if sys.platform != "emscripten":
        return
    try:
        flag = "true" if is_resume else "false"
        platform.window.eval(f"window.__heistAuth && window.__heistAuth.claimSlot({int(player_id)}, {flag});")
    except Exception as e:
        log_diag("WARN", f"Error starting slot claim: {e}")


def pop_claim_result():
    if sys.platform != "emscripten":
        return ""
    try:
        return str(platform.window.eval("window.__heistAuth ? window.__heistAuth.popClaimResult() : ''"))
    except Exception:
        return ""


def pop_kicked_flag():
    if sys.platform != "emscripten":
        return False
    try:
        return str(platform.window.eval("window.__heistAuth ? window.__heistAuth.popKicked() : '0'")) == "1"
    except Exception:
        return False


def send_telemetry( class_id, player_id, player, state, victory_type=None,
                    opened_doors=None, solved_chests=None, rescued_npcs=None,
                    sin_bin_offences=0, sin_bin_until=0,
                ):
    if sys.platform != "emscripten" or not player:
        return
    if not FIREBASE_URL or "YOUR-FIREBASE-PROJECT-ID" in FIREBASE_URL:
        return

    payload_dict = {
        "id": int(player_id),
        "score": max(0, min(50000, int(getattr(player, "score", 0)))),
        "inventory": [str(x)[:40] for x in getattr(player, "inventory", [])][:100],
        "sin_binned": state == "sin_bin",
        "escaped": state == "victory",
        "updated_at": int(time.time()),
        "sin_bin_offences": max(0, min(99, int(sin_bin_offences or 0))),
        "sin_bin_until": max(0, int(sin_bin_until or 0)),
    }
    if state == "victory" and victory_type:
        payload_dict["victory_type"] = str(victory_type)[:32]
    if opened_doors:
        payload_dict["opened_doors"] = [str(d)[:16] for d in opened_doors][:100]
    if solved_chests:
        payload_dict["solved_chests"] = [str(c)[:40] for c in solved_chests][:100]
    if rescued_npcs:
        payload_dict["rescued_npcs"] = [str(n)[:40] for n in rescued_npcs][:100]

    try:
        platform.window.eval(
            f"window.__heistAuth && window.__heistAuth.sendTelemetry({int(player_id)}, {json.dumps(payload_dict)});"
        )
    except Exception as e:
        log_diag("WARN", f"Telemetry error: {e}")


def init_focus_tracker():
    """
    Registers persistent JavaScript blur and visibilitychange listeners inside
    a private closure so students cannot overwrite the state flag from DevTools.
    """
    global _FOCUS_TOKEN
    _FOCUS_TOKEN = hex(random.getrandbits(64))
    if sys.platform == "emscripten":
        js_code = r"""
            (function() {
                if (window.__hChk) return;
                const TOKEN = "__TOKEN__";
                let lost = false;
                const mark = () => { lost = true; };

                window.addEventListener('blur', mark);
                document.addEventListener('visibilitychange', function() {
                    if (document.hidden || document.visibilityState !== 'visible') {
                        lost = true;
                    }
                });
                try {
                    if (window.top && window.top !== window) {
                        window.top.addEventListener('blur', mark);
                        window.top.document.addEventListener('visibilitychange', function() {
                            if (window.top.document.hidden) lost = true;
                        });
                    }
                } catch (e) {}

                Object.defineProperty(window, '__hChk', {
                    configurable: false,
                    writable: false,
                    value: function(cmd, tok) {
                        if (cmd === "reset") {
                            if (tok === TOKEN) lost = false;
                            return "0";
                        }
                        let topHidden = false;
                        let topFocused = true;
                        try {
                            if (window.top && window.top !== window) {
                                topHidden = !!window.top.document.hidden;
                                topFocused = window.top.document.hasFocus();
                            }
                        } catch (e) {}

                        const nativeOk = Function.prototype.toString.call(document.hasFocus).includes('[native code]');
                        if (!nativeOk || lost || document.hidden || !document.hasFocus() || topHidden || !topFocused) {
                            lost = false;
                            return "1";
                        }
                        return "0";
                    }
                });
            })();
        """.replace("__TOKEN__", _FOCUS_TOKEN)
        try:
            platform.window.eval(js_code)
        except Exception as e:
            log_diag("WARN", f"Could not install JS focus tracker: {e}")


def reset_focus_latch():
    if sys.platform == "emscripten":
        try:
            platform.window.eval(f'window.__hChk && window.__hChk("reset", "{_FOCUS_TOKEN}");')
        except Exception as e:
            log_diag("WARN", f"Error resetting focus latch in JS: {e}")


def check_browser_focus_lost():
    if sys.platform == "emscripten":
        try:
            res = platform.window.eval('window.__hChk ? window.__hChk("check") : "1";')
            return str(res) == "1"
        except Exception as e:
            log_diag("WARN", f"Focus check error: {e}")
    return False


def is_browser_window_maximised():
    """
    Checks that the browser window occupies at least 85% of available screen
    width and 75% of available screen height (to prevent side-by-side split
    screen with an AI or calculator window). Always returns True off-web.
    """
    if sys.platform != "emscripten":
        return True
    try:
        res = platform.window.eval("""
            (function() {
                var w = window;
                try {
                    if (window.top && window.top.outerWidth) w = window.top;
                } catch (e) {}
                var scr = w.screen || window.screen;
                if (!scr || !scr.availWidth || !scr.availHeight) return "1";
                return (w.outerWidth >= scr.availWidth * 0.85 && w.outerHeight >= scr.availHeight * 0.75) ? "1" : "0";
            })()
        """)
        return str(res) == "1"
    except Exception as e:
        log_diag("WARN", f"Window size check error: {e}")
        return True


def init_asset_bridge():
    """
    Installs window.__heistAssets under Emscripten. Fetches WebP/PNG/JPG
    background patches asynchronously, decodes (and scales) them with the
    browser's native ImageBitmap + <canvas> pipeline, and hands raw RGBA bytes
    to Python so pygame.image.frombytes() bypasses WASM SDL2_image limits.
    """
    if sys.platform != "emscripten":
        return

    js_code = r"""
    (function() {
        if (window.__heistAssets) return;
        const inFlight = {};
        const ready = {};
        const stagedB64 = {};

        function bytesToBase64(bytes) {
            const chunkSize = 16384;
            let binary = "";
            for (let i = 0; i < bytes.length; i += chunkSize) {
                const slice = bytes.subarray(i, Math.min(i + chunkSize, bytes.length));
                binary += String.fromCharCode.apply(null, slice);
            }
            return btoa(binary);
        }

        async function requestImage(key, url, targetW, targetH) {
            if (inFlight[key] || Object.prototype.hasOwnProperty.call(ready, key)) return;
            inFlight[key] = true;
            try {
                const resp = await fetch(url);
                if (!resp.ok) {
                    ready[key] = { w: 0, h: 0, b64: null, error: "HTTP " + resp.status + " for " + url };
                    return;
                }
                const blob = await resp.blob();
                const bitmap = await createImageBitmap(blob);
                const w = (targetW && targetW > 0) ? targetW : bitmap.width;
                const h = (targetH && targetH > 0) ? targetH : bitmap.height;

                const canvas = document.createElement("canvas");
                canvas.width = w;
                canvas.height = h;
                const ctx = canvas.getContext("2d");
                ctx.drawImage(bitmap, 0, 0, w, h);
                bitmap.close();

                const rgba = ctx.getImageData(0, 0, w, h).data;
                ready[key] = { w, h, b64: bytesToBase64(rgba), error: null };
            } catch (err) {
                ready[key] = { w: 0, h: 0, b64: null, error: String(err) };
            } finally {
                delete inFlight[key];
            }
        }

        function popNextMetaJson() {
            const keys = Object.keys(ready);
            if (keys.length === 0) return "";
            const k = keys[0];
            const item = ready[k];
            delete ready[k];
            if (item.b64) {
                stagedB64[k] = item.b64;
            }
            return JSON.stringify({ key: k, w: item.w, h: item.h, error: item.error || null });
        }

        function takeStagedB64(key) {
            const val = stagedB64[key] || "";
            delete stagedB64[key];
            return val;
        }

        window.__heistAssets = {
            requestImage,
            popNextMetaJson,
            takeStagedB64
        };
    })();
    """
    try:
        platform.window.eval(js_code)
    except Exception as e:
        log_diag("WARN", f"Could not install JS asset bridge: {e}")


def request_bg_image(key, url, width_px=None, height_px=None):
    """
    Queues an asynchronous HTTP fetch and browser-side RGBA decode for a
    background patch under Emscripten.
    """
    if sys.platform != "emscripten":
        return False
    init_asset_bridge()
    w = int(width_px) if width_px else 0
    h = int(height_px) if height_px else 0
    try:
        platform.window.eval(
            f"window.__heistAssets && window.__heistAssets.requestImage("
            f"{json.dumps(str(key))}, {json.dumps(str(url))}, {w}, {h});"
        )
        return True
    except Exception as e:
        log_diag("WARN", f"Error requesting background image '{url}': {e}")
        return False


def pop_loaded_bg_images():
    """
    Pops at most one completed background patch per frame from window.__heistAssets.
    Returns dict mapping key -> (rgba_bytes_or_None, width, height, error_or_None).
    """
    if sys.platform != "emscripten":
        return {}
    try:
        meta_json = str(
            platform.window.eval(
                "window.__heistAssets ? window.__heistAssets.popNextMetaJson() : ''"
            )
        )
        if not meta_json:
            return {}
        meta = json.loads(meta_json)
    except Exception as e:
        log_diag("WARN", f"Error polling loaded background metadata: {e}")
        return {}

    key = meta.get("key")
    if not key:
        return {}
    err = meta.get("error")
    if err:
        log_diag("ERROR", f"Background image '{key}' failed to load: {err}")
        return {key: (None, 0, 0, err)}

    w = int(meta.get("w") or 0)
    h = int(meta.get("h") or 0)
    try:
        b64_data = str(
            platform.window.eval(
                f"window.__heistAssets ? window.__heistAssets.takeStagedB64({json.dumps(str(key))}) : ''"
            )
        )
        if not b64_data:
            return {key: (None, 0, 0, "Empty pixel buffer returned")}
        return {key: (base64.b64decode(b64_data), w, h, None)}
    except Exception as e:
        log_diag("ERROR", f"Failed decoding base64 RGBA for '{key}': {e}")
        return {key: (None, 0, 0, str(e))}

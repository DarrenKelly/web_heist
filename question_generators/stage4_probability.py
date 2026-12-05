"""
Dynamic Question Generators for Probability & Chance
Corresponds to data/banks/stage4_probability.json
"""

import math
import random


def gen_prob_100(q):
    cond, fav = random.choice([
        ("a number greater than 4", 2), ("a number less than 3", 2),
        ("a number greater than 3", 3), ("an even number", 3), ("a number less than 5", 4)
    ])
    g = math.gcd(fav, 6)
    rn, rd = fav // g, 6 // g
    q["question"] = (
        f"A fair 6-sided die is rolled once.\n"
        f"What is the probability of rolling {cond}?\n"
        f"Give your answer as a simplified fraction."
    )
    q["accepted_answers"] = [f"{rn}/{rd}"]
    q["worked_solution"] = f"{fav}/6 simplifies to {rn}/{rd}."


def gen_prob_150(q):
    p = random.choice([0.15, 0.25, 0.35, 0.45, 0.65, 0.75, 0.85])
    comp = round(1.0 - p, 2)
    pct = int(round(comp * 100))
    g = math.gcd(pct, 100)
    q["question"] = (
        f"The probability that it rains in Sydney tomorrow is {p:.2f}.\n"
        f"What is the probability that it does NOT rain\n"
        f"(as a decimal)?"
    )
    q["accepted_answers"] = [f"{comp:.2f}", f"{comp:.2f}".lstrip("0"), f"{pct}%", f"{pct // g}/{100 // g}"]
    q["worked_solution"] = f"P(not rain) = 1 − {p:.2f} = {comp:.2f}."


def gen_prob_200(q):
    r, g_c, y = random.choice([(5, 7, 8), (4, 9, 7), (6, 8, 6), (8, 5, 7), (10, 4, 6), (2, 11, 7)])
    gcd_v = math.gcd(r, 20)
    rn, rd = r // gcd_v, 20 // gcd_v
    dec = r / 20.0
    dec_s = f"{dec:.2f}".rstrip("0").rstrip(".")
    q["question"] = (
        f"A bag of lollies holds {r} red, {g_c} green, and {y} yellow snakes.\n"
        f"What is the probability of picking a red snake?\n"
        f"(Give as a simplified fraction or decimal)"
    )
    q["accepted_answers"] = [f"{rn}/{rd}", dec_s, f"{dec:.2f}", f"{r * 5}%"]
    q["worked_solution"] = f"Total = 20. P(red) = {r}/20 = {rn}/{rd} = {dec_s}."


def gen_prob_250(q):
    p = random.choice([0.2, 0.25, 0.3, 0.4, 0.6, 0.7])
    n = random.choice([100, 200, 300, 400])
    ans = int(round(p * n))
    q["question"] = (
        f"A spinner lands on blue with a probability of {p}.\n"
        f"If you spin it {n} times, how many times\n"
        f"would you expect it to land on blue?"
    )
    q["accepted_answers"] = [str(ans), f"{ans} times"]
    q["worked_solution"] = f"Expected frequency = {p} × {n} = {ans}."


def gen_prob_300(q):
    label, fav = random.choice([
        ("a Heart", 13), ("a Red card", 26), ("an Ace", 4), ("a King or Queen", 8)
    ])
    g = math.gcd(fav, 52)
    rn, rd = fav // g, 52 // g
    ans_list = [f"{rn}/{rd}"]
    if fav in (13, 26):
        dec = fav / 52.0
        ans_list.extend([f"{dec:g}", f"{int(dec * 100)}%"])
    q["question"] = (
        f"One card is drawn at random from a standard 52-card deck.\n"
        f"What is the probability of drawing {label}?\n"
        f"(Give as a simplified fraction)"
    )
    q["accepted_answers"] = ans_list
    q["worked_solution"] = f"{fav}/52 simplifies to {rn}/{rd}."


def gen_prob_350(q):
    b, r, w = random.choice([(6, 9, 5), (4, 10, 6), (8, 7, 5), (5, 8, 7), (2, 11, 7)])
    non_b = 20 - b
    g = math.gcd(non_b, 20)
    rn, rd = non_b // g, 20 // g
    dec = non_b / 20.0
    dec_s = f"{dec:.2f}".rstrip("0").rstrip(".")
    q["question"] = (
        f"A jar contains {b} blue, {r} red, and {w} white marbles.\n"
        f"What is the probability of NOT picking a blue marble?\n"
        f"(Give as a simplified fraction or decimal)"
    )
    q["accepted_answers"] = [f"{rn}/{rd}", dec_s, f"{dec:.2f}", f"{non_b * 5}%"]
    q["worked_solution"] = f"Non-blue = {non_b}/20 = {rn}/{rd} = {dec_s}."


def gen_prob_450(q):
    tot = random.choice([28, 30, 32, 35])
    both = random.randint(5, 8)
    a = random.randint(14, 18)
    b = random.randint(12, 16)
    neither = tot - (a + b - both)
    if neither < 2:
        tot = a + b - both + random.randint(3, 6)
        neither = tot - (a + b - both)
    q["question"] = (
        f"In a class of {tot} students, {a} play soccer,\n"
        f"{b} play basketball, and {both} play BOTH sports.\n"
        f"How many students play NEITHER sport?"
    )
    q["accepted_answers"] = [str(neither), f"{neither} students"]
    q["worked_solution"] = f"At least one = {a} + {b} − {both} = {a + b - both}. Neither = {tot} − {a + b - both} = {neither}."


def gen_prob_500(q):
    tot = random.choice([35, 40, 45])
    neither = random.randint(4, 8)
    at_least = tot - neither
    both = random.randint(5, 10)
    a = random.randint(at_least // 2, at_least - 5)
    b = at_least + both - a
    q["question"] = (
        f"In a survey of {tot} students, {a} like maths,\n"
        f"{b} like science, and {neither} like neither subject.\n"
        f"How many students like BOTH maths and science?"
    )
    q["accepted_answers"] = [str(both), f"{both} students"]
    q["worked_solution"] = f"At least one = {tot} − {neither} = {at_least}. Both = {a} + {b} − {at_least} = {both}."


def gen_prob_550(q):
    bp = random.randint(6, 10)
    bn = random.randint(3, 5)
    gp = random.randint(5, 8)
    gn = 25 - (bp + bn + gp)
    g = math.gcd(gp, 25)
    rn, rd = gp // g, 25 // g
    dec = gp / 25.0
    dec_s = f"{dec:.2f}".rstrip("0").rstrip(".")
    q["question"] = (
        f"In a class of 25 students: {bp} boys play sport,\n"
        f"{bn} boys do not, {gp} girls play sport, and {gn} girls do not.\n"
        f"What is the probability a random student is a girl\n"
        f"who plays sport? (Give as a simplified fraction or decimal)"
    )
    q["accepted_answers"] = [f"{rn}/{rd}", f"{gp}/25", dec_s, f"{dec:.2f}", f"{gp * 4}%"]
    q["worked_solution"] = f"{gp} out of 25 students → {rn}/{rd} = {dec_s}."


def gen_prob_600(q):
    num, den = random.choice([(3, 5), (2, 5), (3, 4), (2, 3), (5, 8), (3, 8)])
    k = random.randint(3, 7)
    blue = num * k
    red = (den - num) * k
    q["question"] = (
        f"A bag contains {blue} blue marbles and some red marbles.\n"
        f"If the probability of randomly picking a blue marble\n"
        f"is {num}/{den}, how many RED marbles are in the bag?"
    )
    q["accepted_answers"] = [str(red), f"{red} marbles"]
    q["worked_solution"] = f"{num} parts = {blue} → 1 part = {k}. Red = {den - num} × {k} = {red}."


def gen_prob_400(q):
    word = random.choice([
        "MATHEMATICS",
        "CALCULATOR",
        "FRACTIONS",
        "TRIANGLE",
        "EQUATION",
        "HEXAGON",
        "ALGEBRA",
        "DECIMAL",
        "PERCENT",
        "NUMBER",
        "PRISM",
        "RATIO",
    ])
    ask_vowel = random.choice([True, False])
    vowels = set("AEIOU")
    matching = [ch for ch in word if (ch in vowels) == ask_vowel]
    cnt = len(matching)
    tot = len(word)
    g = math.gcd(cnt, tot)
    rn, rd = cnt // g, tot // g

    if ask_vowel:
        target_desc = "a vowel (A, E, I, O, U)"
        kind_plural = "vowels"
    else:
        target_desc = "a consonant (not A, E, I, O, U)"
        kind_plural = "consonants"

    q["question"] = (
        f"One letter is chosen at random from the word\n"
        f"{word}.\n"
        f"What is the probability that it is {target_desc}?\n"
        f"Give your answer as a fraction."
    )
    answers = [f"{rn}/{rd}"]
    if f"{cnt}/{tot}" not in answers:
        answers.append(f"{cnt}/{tot}")
    q["accepted_answers"] = answers
    simp_note = f" = {rn}/{rd}" if g > 1 else ""
    q["worked_solution"] = (
        f"{word} has {tot} letters, of which {cnt} are {kind_plural} ({', '.join(matching)}). "
        f"Probability = {cnt}/{tot}{simp_note}."
    )


GENERATORS = {
    "prob_100": gen_prob_100,
    "prob_150": gen_prob_150,
    "prob_200": gen_prob_200,
    "prob_250": gen_prob_250,
    "prob_300": gen_prob_300,
    "prob_350": gen_prob_350,
    "prob_400": gen_prob_400,
    "prob_450": gen_prob_450,
    "prob_500": gen_prob_500,
    "prob_550": gen_prob_550,
    "prob_600": gen_prob_600,
}

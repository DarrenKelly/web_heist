"""
Dynamic Question Generators for Integers & Order of Operations
Corresponds to data/banks/stage4_integers.json
"""

import random


def gen_int_100(q):
    a = random.randint(4, 12)
    b = random.randint(10, 18)
    c = random.randint(6, 15)
    ans = -a + b - c
    q["question"] = f"Evaluate:\n−{a} + {b} − {c}"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"−{a} + {b} = {-a + b}, then {-a + b} − {c} = {ans}."


def gen_int_150(q):
    a = random.randint(4, 15)
    b = random.randint(6, 19)
    ans = a + b
    q["question"] = f"Evaluate:\n{a} − (−{b})"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"{a} − (−{b}) = {a} + {b} = {ans}."


def gen_int_200(q):
    d = random.randint(2, 5)
    a = random.randint(2, 5) * d
    b = random.randint(3, 9)
    ans = -(a * b // d)
    q["question"] = f"Evaluate:\n(−{a}) × (−{b}) ÷ (−{d})"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"(−{a}) × (−{b}) = {a * b}. {a * b} ÷ (−{d}) = {ans}."


def gen_int_250(q):
    a = random.randint(3, 10)
    b = random.randint(2, 5)
    c = random.randint(4, 9)
    d = random.choice([2, 3, 4])
    e = d * random.randint(2, 5)
    ans = a + b * c - (e // d)
    q["question"] = f"Using the order of operations (BIDMAS), evaluate:\n{a} + {b} × {c} − {e} ÷ {d}"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"{a} + {b * c} − {e // d} = {ans}."


def gen_int_300(q):
    start = random.randint(2, 7)
    rise = random.randint(9, 16)
    drop = random.randint(10, 18)
    ans = -start + rise - drop
    q["question"] = (
        f"At midnight in Thredbo the temperature was −{start}°C.\n"
        f"By midday it rose by {rise}°C, then dropped {drop}°C by evening.\n"
        f"What was the evening temperature (in °C)?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°c", f"{ans}°"]
    q["worked_solution"] = f"−{start} + {rise} − {drop} = {ans}°C."


def gen_int_350(q):
    a = random.randint(2, 5)
    diff = random.randint(3, 5)
    y = random.randint(2, 6)
    x = y + diff
    c = random.randint(5, 16)
    ans = a * (diff ** 2) - c
    q["question"] = f"Evaluate using the order of operations:\n{a} × ({x} − {y})² − {c}"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"{a} × {diff}² − {c} = {a * diff * diff} − {c} = {ans}."


def gen_int_400(q):
    a = random.randint(3, 6)
    b = random.randint(2, 3)
    ans = (a ** 2) + ((-b) ** 3)
    q["question"] = f"Evaluate:\n(−{a})² + (−{b})³"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"(−{a})² = {a * a} and (−{b})³ = {-b ** 3}. Total = {ans}."


def gen_int_450(q):
    start = random.randint(90, 160)
    rate = random.choice([20, 25, 30, 35])
    mins = random.randint(3, 5)
    rise = random.randint(50, 110)
    ans = -start - rate * mins + rise
    q["question"] = (
        f"A submarine is at an elevation of −{start} m.\n"
        f"It dives {rate} m per minute for {mins} minutes,\n"
        f"then rises {rise} m. What is its new elevation\n"
        f"(in m, include the − sign)?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}m", f"{ans} m"]
    q["worked_solution"] = f"−{start} − ({rate} × {mins}) + {rise} = {ans} m."


def gen_int_500(q):
    q_val = random.randint(3, 7)
    diff = random.randint(2, 4)
    x = random.randint(4, 9)
    y = x + diff
    num = q_val * diff
    a = random.randint(2, 5)
    b = random.randint(3, 7)
    ans = (q_val ** 2) + a * b
    q["question"] = f"Evaluate:\n[−{num} ÷ ({x} − {y})]² − {a} × (−{b})"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"[−{num} ÷ (−{diff})]² + {a * b} = {q_val}² + {a * b} = {ans}."


def gen_int_550(q):
    c_pts = random.choice([4, 5])
    w_pts = random.choice([2, 3])
    corr = random.randint(10, 18)
    wrong = random.randint(3, 8)
    ans = corr * c_pts - wrong * w_pts
    q["question"] = (
        f"In a maths quiz, a correct answer scores +{c_pts} points\n"
        f"and a wrong answer scores −{w_pts} points.\n"
        f"If Sam gets {corr} correct and {wrong} wrong, what is Sam's total score?"
    )
    q["accepted_answers"] = [str(ans), f"{ans} pts", f"{ans} points"]
    q["worked_solution"] = f"{corr} × {c_pts} − {wrong} × {w_pts} = {ans}."


def gen_int_600(q):
    big = random.randint(3, 7)
    small = -(big + random.randint(2, 6))
    prod = big * small
    s = big + small
    q["question"] = (
        f"Two integers have a product of −{abs(prod)} and a sum of −{abs(s)}.\n"
        f"What is the SMALLER (more negative) of the two integers?"
    )
    q["accepted_answers"] = [str(small)]
    q["worked_solution"] = f"The integers are {small} and {big}. The smaller is {small}."


GENERATORS = {
    "int_100": gen_int_100,
    "int_150": gen_int_150,
    "int_200": gen_int_200,
    "int_250": gen_int_250,
    "int_300": gen_int_300,
    "int_350": gen_int_350,
    "int_400": gen_int_400,
    "int_450": gen_int_450,
    "int_500": gen_int_500,
    "int_550": gen_int_550,
    "int_600": gen_int_600,
}

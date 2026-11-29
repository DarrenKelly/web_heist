"""
Dynamic Question Generators for Emergency Fallback Questions
"""

import random


def gen_fallback_1(q):
    f1 = random.randint(7, 14)
    f2 = random.randint(6, 12)
    ans = f1 * f2
    q["question"] = f"What is {f1} × {f2}?"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"{f1} × {f2} = {ans}."


def gen_fallback_2(q):
    a = random.choice([2, 3, 4])
    ans = random.randint(3, 9)
    c = random.randint(2, 10)
    b = a * ans + c
    q["question"] = f"Solve for x:\n{a}x + {c} = {b}"
    q["accepted_answers"] = [str(ans), f"x={ans}", f"x = {ans}"]
    q["worked_solution"] = f"{a}x = {b - c} → x = {ans}."


def gen_fallback_3(q):
    pct = random.choice([10, 15, 20, 25, 30])
    val = random.choice([100, 200, 300, 400, 500])
    ans = (pct * val) // 100
    q["question"] = f"Calculate {pct}% of {val}"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"({pct} ÷ 100) × {val} = {ans}."


def gen_fallback_4(q):
    root = random.randint(7, 16)
    sq = root * root
    q["question"] = f"What is the square root of {sq}?"
    q["accepted_answers"] = [str(root)]
    q["worked_solution"] = f"√{sq} = {root}."


GENERATORS = {
    "fallback_1": gen_fallback_1,
    "fallback_2": gen_fallback_2,
    "fallback_3": gen_fallback_3,
    "fallback_4": gen_fallback_4,
}

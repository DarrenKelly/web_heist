"""
Dynamic Question Generators for Fractions, Decimals & Percentages
Corresponds to data/banks/stage4_fdp.json
"""

import math
import random


def gen_fdp_100(q):
    n, d = random.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (5, 6), (3, 7), (5, 8)])
    k = random.randint(3, 7)
    q["question"] = f"Write the fraction {n * k}/{d * k} in its simplest form."
    q["accepted_answers"] = [f"{n}/{d}"]
    q["worked_solution"] = f"Divide top and bottom by {k} → {n}/{d}."


def gen_fdp_150(q):
    n, d = random.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (5, 6), (3, 8), (5, 8)])
    mult = random.randint(7, 19)
    qty = d * mult
    ans = n * mult
    q["question"] = f"Calculate {n}/{d} of {qty}."
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"{qty} ÷ {d} = {mult}, then {mult} × {n} = {ans}."


def gen_fdp_200(q):
    pct = random.choice([10, 15, 20, 25, 30, 35, 40])
    amt = random.choice([120, 160, 200, 240, 300, 400])
    ans = (pct * amt) // 100
    q["question"] = f"Calculate {pct}% of ${amt}."
    q["accepted_answers"] = [str(ans), f"${ans}", f"{ans}.00", f"${ans}.00"]
    q["worked_solution"] = f"({pct} ÷ 100) × ${amt} = ${ans}."


def gen_fdp_250(q):
    n, d = random.choice([
        (3, 20), (7, 20), (9, 20), (11, 20), (13, 20), (17, 20),
        (7, 25), (9, 25), (12, 25), (16, 25), (19, 25), (3, 10), (7, 10)
    ])
    ans = (n * 100) // d
    q["question"] = f"Convert the fraction {n}/{d} into a percentage."
    q["accepted_answers"] = [f"{ans}%", str(ans)]
    q["worked_solution"] = f"({n}/{d}) × 100% = {ans}%."


def gen_fdp_300(q):
    n1, d1, n2, d2 = random.choice([
        (2, 3, 1, 4), (1, 3, 1, 4), (2, 5, 1, 3),
        (3, 5, 1, 4), (1, 2, 2, 5), (1, 3, 2, 5), (3, 4, 1, 5)
    ])
    num = n1 * d2 + n2 * d1
    den = d1 * d2
    g = math.gcd(num, den)
    rn, rd = num // g, den // g
    q["question"] = f"Calculate {n1}/{d1} + {n2}/{d2}.\nWrite your answer as a simplified fraction."
    q["accepted_answers"] = [f"{rn}/{rd}"]
    q["worked_solution"] = f"{n1 * d2}/{den} + {n2 * d1}/{den} = {rn}/{rd}."


def gen_fdp_350(q):
    pct = random.choice([15, 20, 25, 30])
    orig = random.choice([80, 120, 160, 200, 240])
    disc = (orig * pct) // 100
    sale = orig - disc
    q["question"] = f"A ${orig} pair of sneakers is discounted by {pct}%.\nWhat is the sale price?"
    q["accepted_answers"] = [str(sale), f"${sale}", f"{sale}.00", f"${sale}.00"]
    q["worked_solution"] = f"Discount = ${disc}. Sale price = ${orig} − ${disc} = ${sale}."


def gen_fdp_400(q):
    orig = random.choice([45, 55, 65, 75, 85, 95, 115, 125])
    gst = orig * 0.1
    final = orig + gst
    q["question"] = f"A skateboard costs ${orig} before GST.\nIf 10% GST is added, what is the final price?"
    q["accepted_answers"] = [f"{final:.1f}", f"{final:.2f}", f"${final:.1f}", f"${final:.2f}"]
    q["worked_solution"] = f"10% of ${orig} = ${gst:.2f}. Final price = ${final:.2f}."


def gen_fdp_450(q):
    cost = random.choice([100, 150, 200, 250, 400])
    pct = random.choice([10, 20, 25, 30, 40])
    sell = cost + (cost * pct) // 100
    q["question"] = f"A bicycle is bought for ${cost} and sold for ${sell}.\nCalculate the percentage profit."
    q["accepted_answers"] = [f"{pct}%", str(pct)]
    q["worked_solution"] = f"Profit = ${sell - cost}. ({sell - cost} ÷ {cost}) × 100% = {pct}%."


def gen_fdp_500(q):
    a, b, c, d = random.choice([
        (3, 4, 9, 8), (2, 3, 4, 9), (5, 6, 5, 3),
        (4, 5, 8, 15), (3, 5, 9, 10), (5, 8, 15, 16)
    ])
    num, den = a * d, b * c
    g = math.gcd(num, den)
    rn, rd = num // g, den // g
    accepted = [f"{rn}/{rd}"]
    if rn > rd:
        accepted.append(f"{rn // rd} {rn % rd}/{rd}")
        if rd in (2, 4, 5, 8, 10):
            accepted.append(f"{rn / rd:g}")
    q["question"] = f"Evaluate ({a}/{b}) ÷ ({c}/{d}).\nWrite your answer as a simplified fraction."
    q["accepted_answers"] = accepted
    q["worked_solution"] = f"({a}/{b}) × ({d}/{c}) = {num}/{den} = {rn}/{rd}."


def gen_fdp_550(q):
    pct = random.choice([20, 25, 30])
    orig = random.choice([80, 100, 120, 160, 200])
    sale = (orig * (100 - pct)) // 100
    q["question"] = f"After a {pct}% discount, a hoodie costs ${sale}.\nWhat was the ORIGINAL price before the discount?"
    q["accepted_answers"] = [str(orig), f"${orig}", f"{orig}.00", f"${orig}.00"]
    q["worked_solution"] = f"{100 - pct}% = ${sale} → 100% = ${orig}."


def gen_fdp_600(q):
    orig = random.choice([100, 200, 300, 400, 500])
    pct = random.choice([10, 20])
    after_mon = (orig * (100 + pct)) // 100
    after_tue = (after_mon * (100 - pct)) // 100
    q["question"] = (
        f"A ${orig} share rises in value by {pct}% on Monday,\n"
        f"then falls by {pct}% on Tuesday.\n"
        f"What is the share worth at the end of Tuesday?"
    )
    q["accepted_answers"] = [str(after_tue), f"${after_tue}", f"{after_tue}.00", f"${after_tue}.00"]
    q["worked_solution"] = f"Monday: ${after_mon}. Tuesday: ${after_tue}."


GENERATORS = {
    "fdp_100": gen_fdp_100,
    "fdp_150": gen_fdp_150,
    "fdp_200": gen_fdp_200,
    "fdp_250": gen_fdp_250,
    "fdp_300": gen_fdp_300,
    "fdp_350": gen_fdp_350,
    "fdp_400": gen_fdp_400,
    "fdp_450": gen_fdp_450,
    "fdp_500": gen_fdp_500,
    "fdp_550": gen_fdp_550,
    "fdp_600": gen_fdp_600,
}

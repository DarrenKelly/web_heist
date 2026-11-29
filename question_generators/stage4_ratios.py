"""
Dynamic Question Generators for Ratios & Rates
Corresponds to data/banks/stage4_ratios.json
"""

import math
import random


def gen_rat_100(q):
    a, b = random.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (3, 7), (5, 6)])
    k = random.randint(4, 12)
    q["question"] = f"Write the ratio {a * k} : {b * k} in its simplest form."
    q["accepted_answers"] = [f"{a}:{b}", f"{a} : {b}", f"{a} to {b}"]
    q["worked_solution"] = f"Divide both terms by {k} → {a} : {b}."


def gen_rat_150(q):
    a, b = random.choice([(2, 5), (3, 4), (3, 5), (4, 7), (5, 6)])
    k = random.randint(4, 9)
    ans = b * k
    q["question"] = f"Find the missing value x in this equivalent ratio:\n{a} : {b} = {a * k} : x"
    q["accepted_answers"] = [str(ans), f"x={ans}", f"x = {ans}"]
    q["worked_solution"] = f"Multiply by {k}: x = {b} × {k} = {ans}."


def gen_rat_200(q):
    rate = random.choice([10, 12, 12.5, 14, 15])
    litres = random.choice([20, 24, 32, 36, 40])
    dist = int(rate * litres)
    rate_s = str(int(rate)) if rate == int(rate) else f"{rate:.1f}"
    q["question"] = (
        f"A car uses {litres} litres of petrol to travel {dist} km.\n"
        f"Calculate the car's fuel rate in km per litre."
    )
    q["accepted_answers"] = [rate_s, f"{rate_s} km/l", f"{rate_s}km/l"]
    q["worked_solution"] = f"{dist} ÷ {litres} = {rate_s} km per litre."


def gen_rat_250(q):
    cm_val, m_val = random.choice([(40, 2), (50, 2), (25, 1), (60, 3), (50, 3), (75, 3), (20, 1)])
    m_cm = m_val * 100
    g = math.gcd(cm_val, m_cm)
    ra, rb = cm_val // g, m_cm // g
    q["question"] = f"Simplify the ratio {cm_val} cm : {m_val} m\nby converting to the same units first."
    q["accepted_answers"] = [f"{ra}:{rb}", f"{ra} : {rb}", f"{ra} to {rb}"]
    q["worked_solution"] = f"{m_val} m = {m_cm} cm. {cm_val} : {m_cm} simplifies to {ra} : {rb}."


def gen_rat_300(q):
    a, b = random.choice([(2, 3), (3, 5), (2, 5), (3, 7), (4, 5)])
    part = random.choice([10, 12, 15, 20, 25])
    total = (a + b) * part
    larger = max(a, b) * part
    q["question"] = f"Divide ${total} in the ratio {a} : {b}.\nWhat is the value of the LARGER share?"
    q["accepted_answers"] = [str(larger), f"${larger}", f"{larger}.00", f"${larger}.00"]
    q["worked_solution"] = f"Total parts = {a + b}. 1 part = ${part}. Larger share = ${larger}."


def gen_rat_350(q):
    speed = random.choice([70, 80, 90, 100, 110])
    t1 = random.choice([2, 3, 4])
    t2 = t1 + random.choice([2, 3])
    d1, d2 = speed * t1, speed * t2
    q["question"] = (
        f"A train travels {d1} km in {t1} hours at a constant speed.\n"
        f"At this same speed, how far does it travel in {t2} hours (in km)?"
    )
    q["accepted_answers"] = [str(d2), f"{d2}km", f"{d2} km"]
    q["worked_solution"] = f"Speed = {speed} km/h. Distance in {t2} h = {d2} km."


def gen_rat_400(q):
    low_p = random.choice([1.15, 1.20, 1.25, 1.30, 1.35])
    high_p = round(low_p + random.choice([0.15, 0.20, 0.25]), 2)
    if random.choice([True, False]):
        p_a, p_b = low_p, high_p
        best_pack = "Pack A"
    else:
        p_a, p_b = high_p, low_p
        best_pack = "Pack B"
    cost_a = 6 * p_a
    cost_b = 8 * p_b
    best_p = min(p_a, p_b)
    best_p_short = f"{best_p:.2f}".rstrip("0").rstrip(".")
    q["question"] = (
        f"Pack A has 6 muffins for ${cost_a:.2f}.\n"
        f"Pack B has 8 muffins for ${cost_b:.2f}.\n"
        f"What is the unit price (in dollars) of the BETTER VALUE pack?"
    )
    q["accepted_answers"] = [f"{best_p:.2f}", best_p_short, f"${best_p:.2f}", f"${best_p_short}"]
    q["worked_solution"] = (
        f"Pack A = ${p_a:.2f} each; Pack B = ${p_b:.2f} each. "
        f"Better value is {best_pack} at ${best_p:.2f} each."
    )


def gen_rat_450(q):
    a, b = random.choice([(3, 5), (4, 7), (2, 5), (3, 4), (5, 6)])
    part = random.randint(3, 7)
    girls = b * part
    tot = (a + b) * part
    q["question"] = (
        f"The ratio of boys to girls in a club is {a} : {b}.\n"
        f"If there are {girls} girls in the club,\n"
        f"how many students are in the club IN TOTAL?"
    )
    q["accepted_answers"] = [str(tot), f"{tot} students"]
    q["worked_solution"] = f"{b} parts = {girls} → 1 part = {part}. Total = {a + b} × {part} = {tot}."


def gen_rat_500(q):
    a, b, c = random.choice([(2, 3, 4), (1, 3, 5), (2, 3, 5), (1, 4, 5)])
    part = random.choice([15, 20, 25, 30])
    total = (a + b + c) * part
    mid = b * part
    q["question"] = (
        f"A prize of ${total} is shared in the ratio {a} : {b} : {c}.\n"
        f"What is the value of the MIDDLE share?"
    )
    q["accepted_answers"] = [str(mid), f"${mid}", f"{mid}.00", f"${mid}.00"]
    q["worked_solution"] = f"Total parts = {a + b + c}. 1 part = ${part}. Middle share = {b} × ${part} = ${mid}."


def gen_rat_550(q):
    scale_k, cm_val = random.choice([
        (50000, 4), (50000, 6), (50000, 8), (50000, 10),
        (25000, 8), (25000, 12), (100000, 3), (100000, 7)
    ])
    km_val = (cm_val * scale_k) // 100000
    scale_str = f"{scale_k:,}".replace(",", " ")
    q["question"] = (
        f"On a map with a scale of 1 : {scale_str},\n"
        f"two towns are {cm_val} cm apart.\n"
        f"What is the actual distance between them (in km)?"
    )
    q["accepted_answers"] = [str(km_val), f"{km_val}km", f"{km_val} km"]
    q["worked_solution"] = f"{cm_val} × {scale_k} cm = {km_val} km."


def gen_rat_600(q):
    d1, d2, avg = random.choice([
        (15, 60, 25), (18, 54, 24), (21, 60, 27),
        (20, 70, 30), (36, 48, 28), (40, 50, 30)
    ])
    tot_d = d1 + d2
    q["question"] = (
        f"A cyclist rides {d1} km in 1 hour,\n"
        f"then rides another {d2} km in 2 hours.\n"
        f"What is the cyclist's average speed (in km/h)?"
    )
    q["accepted_answers"] = [str(avg), f"{avg}km/h", f"{avg} km/h"]
    q["worked_solution"] = f"Total distance = {tot_d} km in 3 hours → {tot_d} ÷ 3 = {avg} km/h."


GENERATORS = {
    "rat_100": gen_rat_100,
    "rat_150": gen_rat_150,
    "rat_200": gen_rat_200,
    "rat_250": gen_rat_250,
    "rat_300": gen_rat_300,
    "rat_350": gen_rat_350,
    "rat_400": gen_rat_400,
    "rat_450": gen_rat_450,
    "rat_500": gen_rat_500,
    "rat_550": gen_rat_550,
    "rat_600": gen_rat_600,
}

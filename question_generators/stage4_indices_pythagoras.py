"""
Dynamic Question Generators for Indices, Primes & Pythagoras
Corresponds to data/banks/stage4_indices_pythagoras.json
"""

import math
import random


def gen_ind_100(q):
    a = random.randint(3, 9)
    r = random.randint(4, 12)
    sq = r * r
    ans = a * a + r
    q["question"] = f"Evaluate:\n{a}² + √{sq}"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"{a}² + √{sq} = {a * a} + {r} = {ans}."


def gen_ind_150(q):
    hcf = random.choice([6, 8, 9, 12, 14, 15])
    m1, m2 = random.choice([(2, 3), (3, 4), (3, 5), (4, 5)])
    n1, n2 = hcf * m1, hcf * m2
    q["question"] = f"Find the Highest Common Factor (HCF)\nof {n1} and {n2}."
    q["accepted_answers"] = [str(hcf)]
    q["worked_solution"] = f"HCF({n1}, {n2}) = {hcf}."


def gen_ind_200(q):
    a, b = random.choice([(8, 12), (12, 18), (10, 15), (12, 16), (9, 12), (14, 21), (15, 20)])
    ans = (a * b) // math.gcd(a, b)
    q["question"] = f"Find the Lowest Common Multiple (LCM)\nof {a} and {b}."
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"LCM({a}, {b}) = {ans}."


def gen_ind_250(q):
    k = random.randint(4, 12)
    b1 = random.randint(3, 9)
    b2 = random.randint(2, 9)
    ans = k + 1
    q["question"] = f"Using the zero index law, evaluate:\n{k} × {b1}^0 + {b2}^0"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"{k} × 1 + 1 = {ans}."


def gen_ind_300(q):
    base = random.choice([2, 3])
    e1 = random.randint(4, 7)
    e2 = random.randint(3, 5)
    res_e = random.choice([2, 3])
    e3 = e1 + e2 - res_e
    ans = base ** res_e
    q["question"] = f"Using index laws, simplify and evaluate:\n({base}^{e1} × {base}^{e2}) ÷ {base}^{e3}"
    q["accepted_answers"] = [str(ans), f"{base}^{res_e}"]
    q["worked_solution"] = f"{base}^({e1}+{e2}−{e3}) = {base}^{res_e} = {ans}."


def gen_ind_350(q):
    cr = random.choice([2, 3, 4])
    cube = cr ** 3
    b = random.choice([3, 4, 5])
    ans = cr + (b ** 3)
    q["question"] = f"Evaluate:\n(cube root of {cube}) + {b}³"
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"Cube root of {cube} is {cr}, and {b}³ = {b ** 3}. {cr} + {b ** 3} = {ans}."


def gen_pyt_400(q):
    a, b, c = random.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20)])
    q["question"] = (
        f"A right-angled triangle has shorter sides of\n"
        f"{a} cm and {b} cm.\n"
        f"Use Pythagoras' theorem to find the hypotenuse (in cm)."
    )
    q["accepted_answers"] = [str(c), f"{c}cm", f"{c} cm"]
    q["worked_solution"] = f"c = √({a}² + {b}²) = √{c * c} = {c} cm."


def gen_pyt_450(q):
    a, b, c = random.choice([(5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (7, 24, 25)])
    q["question"] = (
        f"A right-angled triangle has a hypotenuse of {c} cm\n"
        f"and one shorter side of {a} cm.\n"
        f"Find the length of the other shorter side (in cm)."
    )
    q["accepted_answers"] = [str(b), f"{b}cm", f"{b} cm"]
    q["worked_solution"] = f"b = √({c}² − {a}²) = √{b * b} = {b} cm."


def gen_pyt_500(q):
    a, b, c = random.choice([(6, 8, 10), (5, 12, 13), (3, 4, 5), (9, 12, 15), (8, 15, 17)])
    q["question"] = (
        f"A {c} m ladder leans against a vertical wall\n"
        f"with its foot {a} m away from the base of the wall.\n"
        f"How high up the wall does the ladder reach (in m)?"
    )
    q["accepted_answers"] = [str(b), f"{b}m", f"{b} m"]
    q["worked_solution"] = f"h = √({c}² − {a}²) = {b} m."


def gen_pyt_550(q):
    a, b, c = random.choice([(7, 24, 25), (8, 15, 17), (9, 12, 15), (12, 16, 20), (5, 12, 13)])
    q["question"] = (
        f"A rectangular paddock is {b} m long and {a} m wide.\n"
        f"A straight fence is built diagonally from one corner\n"
        f"to the opposite corner. How long is the fence (in m)?"
    )
    q["accepted_answers"] = [str(c), f"{c}m", f"{c} m"]
    q["worked_solution"] = f"d = √({b}² + {a}²) = {c} m."


def gen_pyt_600(q):
    a, b, c = random.choice([(8, 15, 17), (5, 12, 13), (6, 8, 10), (9, 12, 15), (7, 24, 25)])
    area = (a * b) // 2
    q["question"] = (
        f"A right-angled triangle has a hypotenuse of {c} cm\n"
        f"and a base of {b} cm.\n"
        f"Calculate the AREA of the triangle (in cm²)."
    )
    q["accepted_answers"] = [str(area), f"{area}cm2", f"{area} cm2", f"{area}cm²"]
    q["worked_solution"] = f"Height = √({c}² − {b}²) = {a} cm. Area = ½ × {b} × {a} = {area} cm²."


GENERATORS = {
    "ind_100": gen_ind_100,
    "ind_150": gen_ind_150,
    "ind_200": gen_ind_200,
    "ind_250": gen_ind_250,
    "ind_300": gen_ind_300,
    "ind_350": gen_ind_350,
    "pyt_400": gen_pyt_400,
    "pyt_450": gen_pyt_450,
    "pyt_500": gen_pyt_500,
    "pyt_550": gen_pyt_550,
    "pyt_600": gen_pyt_600,
}

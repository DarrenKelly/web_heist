"""
Dynamic Question Generators for Algebra & Equations
Corresponds to data/banks/stage4_algebra.json
"""

import random


def gen_alg_100(q):
    a = random.randint(3, 7)
    x_val = random.randint(5, 12)
    b = random.randint(4, 15)
    c = a * x_val - b
    q["question"] = f"Solve for x:\n{a}x − {b} = {c}"
    q["accepted_answers"] = [str(x_val), f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = f"{a}x − {b} = {c} → {a}x = {a * x_val} → x = {x_val}."


def gen_alg_150(q):
    div = random.randint(3, 6)
    quot = random.randint(5, 11)
    b = random.randint(4, 12)
    c = quot + b
    m_val = div * quot
    q["question"] = f"Solve for m:\n(m ÷ {div}) + {b} = {c}"
    q["accepted_answers"] = [str(m_val), f"m={m_val}", f"m = {m_val}"]
    q["worked_solution"] = f"(m ÷ {div}) + {b} = {c} → m ÷ {div} = {quot} → m = {m_val}."


def gen_alg_200(q):
    x_sub = random.randint(4, 9)
    c_coeff = random.randint(3, 5)
    d_const = random.randint(2, 9)
    rhs = c_coeff * x_sub + d_const
    q["question"] = (
        f"To check if x = {x_sub} is the correct solution to\n"
        f"5(x − 2) = {c_coeff}x + {d_const}, you substitute x = {x_sub} into both sides.\n"
        f"What is the numerical value of the Right-Hand Side (RHS)?"
    )
    q["accepted_answers"] = [str(rhs), f"rhs={rhs}"]
    q["worked_solution"] = f"RHS = {c_coeff}({x_sub}) + {d_const} = {rhs}."


def gen_alg_250(q):
    a = random.randint(2, 4)
    b = random.randint(2, 3)
    x_val = random.randint(5, 11)
    c = random.randint(3, 9)
    d = a * (b * x_val - c)
    q["question"] = f"Solve for x:\n{a}({b}x − {c}) = {d}"
    q["accepted_answers"] = [str(x_val), f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = f"{b}x − {c} = {d // a} → {b}x = {b * x_val} → x = {x_val}."


def gen_alg_300(q):
    c = random.randint(2, 4)
    diff = random.randint(3, 5)
    a = c + diff
    x_val = random.randint(5, 12)
    b = random.randint(3, 12)
    d = diff * x_val - b
    q["question"] = f"Solve for x:\n{a}x − {b} = {c}x + {d}"
    q["accepted_answers"] = [str(x_val), f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = f"{diff}x − {b} = {d} → {diff}x = {diff * x_val} → x = {x_val}."


def gen_alg_350(q):
    x_val = random.randint(11, 24)
    y_val = 2 * x_val + 2
    q["question"] = (
        f"The straight line on the grid passes through (0, 2) and (3, 8),\n"
        f"following the linear rule y = 2x + 2.\n"
        f"Use this equation to find the value of x when y = {y_val}."
    )
    q["accepted_answers"] = [str(x_val), f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = f"Substitute y = {y_val}: 2x + 2 = {y_val} → 2x = {2 * x_val} → x = {x_val}."


def gen_alg_400(q):
    x_val = random.randint(12, 24)
    a = random.randint(7, 17)
    b = 2 * x_val - a
    q["question"] = (
        f"Let x be an unknown number.\n"
        f"When x is tripled and then decreased by {a},\n"
        f"the result is equal to x increased by {b}.\n"
        f"Find the value of x."
    )
    q["accepted_answers"] = [str(x_val), f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = f"3x − {a} = x + {b} → 2x = {a + b} → x = {x_val}."


def gen_alg_450(q):
    a = random.randint(2, 5)
    x_val = random.randint(5, 12)
    b = random.randint(3, 11)
    c = random.randint(3, 6)
    prod = a * x_val + b
    rem = prod % c
    if rem != 0:
        b += (c - rem)
        prod = a * x_val + b
    d = prod // c
    q["question"] = f"Solve for x:\n({a}x + {b}) ÷ {c} = {d}"
    q["accepted_answers"] = [str(x_val), f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = f"Multiply by {c}: {a}x + {b} = {prod} → {a}x = {a * x_val} → x = {x_val}."


def gen_alg_500(q):
    a = random.choice([4, 5, 6])
    x_val = random.randint(4, 11)
    b = random.randint(2, 6)
    rhs = a * (x_val + b) - 2 * (x_val - 1)
    q["question"] = f"Expand and simplify to solve for x:\n{a}(x + {b}) − 2(x − 1) = {rhs}"
    q["accepted_answers"] = [str(x_val), f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = (
        f"{a}x + {a * b} − 2x + 2 = {rhs} → {a - 2}x + {a * b + 2} = {rhs} → x = {x_val}."
    )


def gen_alg_550(q):
    x_val = random.randrange(15, 35, 2)
    total = 3 * x_val + 6
    largest = x_val + 4
    q["question"] = (
        f"The sum of three consecutive odd numbers is {total}.\n"
        f"Let the smallest number be x, so the next two are\n"
        f"(x + 2) and (x + 4).\n"
        f"What is the LARGEST of the three numbers?"
    )
    q["accepted_answers"] = [str(largest)]
    q["worked_solution"] = (
        f"3x + 6 = {total} → 3x = {3 * x_val} → x = {x_val}. Largest = {x_val} + 4 = {largest}."
    )


def gen_alg_125(q):
    a = random.randint(2, 5)
    b = random.randint(2, 5)
    x_val = random.randint(2, 7)
    y_abs = random.randint(2, 7)
    ans = a * x_val + b * y_abs
    q["question"] = f"Evaluate {a}x − {b}y when x = {x_val} and y = −{y_abs}."
    q["accepted_answers"] = [str(ans)]
    q["worked_solution"] = f"{a}({x_val}) − {b}(−{y_abs}) = {a * x_val} + {b * y_abs} = {ans}."


def gen_alg_175(q):
    a1 = random.randint(5, 11)
    a2 = random.randint(2, a1 - 2)
    b1 = random.randint(2, 7)
    b2 = random.randint(2, 7)
    ca = a1 - a2
    cb = b1 + b2
    q["question"] = f"Simplify by collecting like terms:\n{a1}a + {b1}b − {a2}a + {b2}b"
    q["accepted_answers"] = [f"{ca}a+{cb}b", f"{ca}a + {cb}b", f"{cb}b+{ca}a", f"{cb}b + {ca}a"]
    q["worked_solution"] = f"({a1}a − {a2}a) + ({b1}b + {b2}b) = {ca}a + {cb}b."


def gen_alg_225(q):
    k = random.randint(2, 6)
    a = random.randint(2, 5)
    b = random.randint(2, 7)
    ka, kb = k * a, k * b
    q["question"] = f"Expand the brackets:\n{k}({a}x − {b})"
    q["accepted_answers"] = [f"{ka}x-{kb}", f"{ka}x - {kb}"]
    q["worked_solution"] = f"{k} × {a}x − {k} × {b} = {ka}x − {kb}."


def gen_alg_275(q):
    hcf = random.randint(3, 7)
    a, b = random.choice([(2, 3), (2, 5), (3, 4), (3, 5), (4, 5)])
    c1, c2 = hcf * a, hcf * b
    q["question"] = f"Factorise completely using the highest common factor:\n{c1}x + {c2}"
    q["accepted_answers"] = [
        f"{hcf}({a}x+{b})", f"{hcf}({a}x + {b})",
        f"{hcf}({b}+{a}x)", f"{hcf}({b} + {a}x)"
    ]
    q["worked_solution"] = f"HCF of {c1} and {c2} is {hcf}. Factorised: {hcf}({a}x + {b})."


def gen_alg_325(q):
    q_num = random.choice([1, 2, 3, 4])
    xr = random.randint(2, 9)
    yr = random.randint(2, 9)
    if q_num == 1:
        pt = f"({xr}, {yr})"
        roman = "i"
        word = "first"
    elif q_num == 2:
        pt = f"(−{xr}, {yr})"
        roman = "ii"
        word = "second"
    elif q_num == 3:
        pt = f"(−{xr}, −{yr})"
        roman = "iii"
        word = "third"
    else:
        pt = f"({xr}, −{yr})"
        roman = "iv"
        word = "fourth"
    q["question"] = (
        f"On the Cartesian plane, in which quadrant\n"
        f"(1, 2, 3, or 4) does the point {pt} lie?"
    )
    q["accepted_answers"] = [str(q_num), roman, word, f"quadrant {q_num}", f"q{q_num}"]
    q["worked_solution"] = f"The signs of {pt} place it in Quadrant {q_num}."


def gen_alg_375(q):
    x1 = random.randrange(-8, 4, 2)
    x2 = random.randrange(6, 16, 2)
    y1 = random.randint(1, 7)
    y2 = random.randint(3, 11)
    mx = (x1 + x2) // 2
    x1_s = f"−{abs(x1)}" if x1 < 0 else str(x1)
    q["question"] = (
        f"Find the x-coordinate of the midpoint\n"
        f"of the interval joining ({x1_s}, {y1}) and ({x2}, {y2})."
    )
    q["accepted_answers"] = [str(mx), f"x={mx}", f"x = {mx}"]
    q["worked_solution"] = f"Midpoint x = ({x1_s} + {x2}) ÷ 2 = {mx}."


def gen_alg_425(q):
    x1 = random.randint(1, 4)
    run = random.randint(2, 5)
    m = random.randint(2, 5)
    y1 = random.randint(1, 6)
    x2 = x1 + run
    y2 = y1 + m * run
    q["question"] = (
        f"A straight line passes through ({x1}, {y1}) and ({x2}, {y2}).\n"
        f"Calculate the gradient (m = rise ÷ run) of this line."
    )
    q["accepted_answers"] = [str(m), f"m={m}", f"m = {m}"]
    q["worked_solution"] = f"Rise = {y2} − {y1} = {m * run}. Run = {x2} − {x1} = {run}. m = {m}."


def gen_alg_525(q):
    x_val = random.randint(4, 11)
    b = random.randint(2, 6)
    perim = 2 * (3 * x_val + b)
    q["question"] = (
        f"A rectangle has length (2x + {b}) cm and width x cm.\n"
        f"If its total perimeter is {perim} cm,\n"
        f"find the value of x."
    )
    q["accepted_answers"] = [str(x_val), f"x={x_val}", f"x = {x_val}", f"{x_val}cm"]
    q["worked_solution"] = f"2(3x + {b}) = {perim} → 6x + {2 * b} = {perim} → x = {x_val}."


GENERATORS = {
    "alg_100": gen_alg_100,
    "alg_150": gen_alg_150,
    "alg_200": gen_alg_200,
    "alg_250": gen_alg_250,
    "alg_300": gen_alg_300,
    "alg_350": gen_alg_350,
    "alg_400": gen_alg_400,
    "alg_450": gen_alg_450,
    "alg_500": gen_alg_500,
    "alg_550": gen_alg_550,
    "alg_125": gen_alg_125,
    "alg_175": gen_alg_175,
    "alg_225": gen_alg_225,
    "alg_275": gen_alg_275,
    "alg_325": gen_alg_325,
    "alg_375": gen_alg_375,
    "alg_425": gen_alg_425,
    "alg_525": gen_alg_525,
}

"""
Dynamic Question Generators for Geometric Reasoning & Shapes
Corresponds to data/banks/stage4_geometry.json
"""

import random


def gen_geo_150(q):
    ang = random.randint(52, 128)
    ans = 180 - ang
    q["question"] = (
        f"Two parallel lines are cut by a transversal.\n"
        f"One of the co-interior angles measures {ang}°.\n"
        f"What is the size of the other co-interior angle?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"Co-interior angles on parallel lines add to 180°. 180° − {ang}° = {ans}°."


def gen_geo_200(q):
    a = random.randrange(46, 84, 2)
    b = random.randrange(40, 76, 2)
    ans = (360 - (a + b)) // 2
    q["question"] = (
        f"In a kite ABCD, the two unequal vertex angles\n"
        f"measure {a}° and {b}°.\n"
        f"What is the size of each of the two equal opposite angles?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = (
        f"Angle sum of a quadrilateral is 360°. Remaining sum = 360° − ({a}° + {b}°) = {360 - a - b}°. "
        f"Each equal angle = {360 - a - b}° ÷ 2 = {ans}°."
    )


def gen_geo_250(q):
    a = random.randint(28, 42)
    b = random.randint(35, 50)
    c = random.randint(40, 55)
    ans = 360 - (a + b + c)
    q["question"] = (
        f"A non-convex (arrowhead) quadrilateral has three acute\n"
        f"interior angles measuring {a}°, {b}°, and {c}°.\n"
        f"What is the size of the fourth (reflex) interior angle?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"Reflex angle = 360° − ({a}° + {b}° + {c}°) = {ans}°."


def gen_geo_300(q):
    ext = random.randint(115, 150)
    interior = random.randint(45, ext - 35)
    ans = ext - interior
    q["question"] = (
        f"An exterior angle of a triangle measures {ext}°.\n"
        f"One of the opposite interior angles is {interior}°.\n"
        f"What is the size of the other opposite interior angle?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"By the exterior angle theorem, {ext}° − {interior}° = {ans}°."


def gen_geo_350(q):
    apex = random.randrange(32, 88, 2)
    ans = (180 - apex) // 2
    q["question"] = (
        f"Triangle ABC is isosceles with AB = AC.\n"
        f"The apex angle BAC measures {apex}°.\n"
        f"What is the size of the base angle ABC?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"Base angles are equal: (180° − {apex}°) ÷ 2 = {ans}°."


def gen_geo_400(q):
    x_val = random.randint(36, 52)
    a = random.randint(6, 18)
    b = 180 - 3 * x_val - a
    q["question"] = (
        f"Two co-interior angles between parallel lines\n"
        f"measure (2x + {a})° and (x + {b})°.\n"
        f"Solve for x."
    )
    q["accepted_answers"] = [str(x_val), f"{x_val}°", f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = (
        f"(2x + {a}) + (x + {b}) = 180 → 3x + {a + b} = 180 → 3x = {3 * x_val} → x = {x_val}."
    )


def gen_geo_450(q):
    top_ang = random.randint(32, 46)
    bot_ang = random.randint(48, 62)
    tot_ang = top_ang + bot_ang
    q["question"] = (
        f"Two parallel horizontal lines are joined by a V-shaped\n"
        f"bend pointing to the right. The top acute angle with the\n"
        f"parallel line is {top_ang}° and the bottom acute angle is {bot_ang}°.\n"
        f"What is the size of the angle at the tip of the bend?"
    )
    q["accepted_answers"] = [str(tot_ang), f"{tot_ang}°", f"{tot_ang} degrees", f"{tot_ang} deg"]
    q["worked_solution"] = f"By alternate angles on parallel lines, tip angle = {top_ang}° + {bot_ang}° = {tot_ang}°."


def gen_geo_475(q):
    scenarios = [
        (
            "Two triangles both have side lengths of 6 cm, 8 cm, and 10 cm.\n"
            "Which congruence test proves they are congruent\n"
            "('SSS', 'SAS', 'AAS', or 'RHS')?",
            "sss",
            "All three pairs of corresponding sides are equal (Side-Side-Side, SSS)."
        ),
        (
            "Two triangles both have side lengths of 6 cm and 9 cm,\n"
            "with the included angle between those sides equal to 50°.\n"
            "Which congruence test proves they are congruent\n"
            "('SSS', 'SAS', 'AAS', or 'RHS')?",
            "sas",
            "Two pairs of matching sides and the included angle satisfy SAS."
        ),
        (
            "Two triangles both have angles of 45° and 70°,\n"
            "and a matching side of 8 cm opposite the 70° angle.\n"
            "Which congruence test proves they are congruent\n"
            "('SSS', 'SAS', 'AAS', or 'RHS')?",
            "aas",
            "Two matching angles and a corresponding side satisfy AAS."
        ),
        (
            "Two right-angled triangles both have a hypotenuse of 13 cm\n"
            "and one matching shorter side of 5 cm.\n"
            "Which congruence test proves they are congruent\n"
            "('SSS', 'SAS', 'AAS', or 'RHS')?",
            "rhs",
            "Right angle, matching hypotenuse, and one other matching side satisfy RHS."
        ),
    ]
    prompt, ans, sol = random.choice(scenarios)
    q["question"] = prompt
    q["accepted_answers"] = [ans]
    q["worked_solution"] = sol


def gen_geo_500(q):
    x_val = random.randint(42, 54)
    a = random.randint(12, 24)
    b = random.randint(8, 18)
    c = 360 - 6 * x_val - a + b
    q["question"] = (
        f"The four interior angles of a quadrilateral are\n"
        f"x°, (x + {a})°, (2x − {b})°, and (2x + {c})°.\n"
        f"Find the value of x."
    )
    q["accepted_answers"] = [str(x_val), f"{x_val}°", f"x={x_val}", f"x = {x_val}"]
    q["worked_solution"] = (
        f"6x + {a - b + c} = 360 → 6x = {6 * x_val} → x = {x_val}."
    )


def gen_geo_550(q):
    scale = random.choice([2, 3, 4])
    ae = random.randint(4, 7)
    ab = ae * scale
    ad = random.randint(5, 9)
    ac = ad * scale
    q["question"] = (
        f"Triangle ABC is similar to Triangle AED (with DE parallel to BC).\n"
        f"If AE = {ae} cm, AB = {ab} cm, and AD = {ad} cm,\n"
        f"how long is the full side AC (in cm)?"
    )
    q["accepted_answers"] = [str(ac), f"{ac}cm", f"{ac} cm"]
    q["worked_solution"] = f"Scale factor = {ab} ÷ {ae} = {scale}. Side AC = {ad} × {scale} = {ac} cm."


def gen_geo_600(q):
    triples = [(6, 8, 10), (8, 15, 17), (5, 12, 13), (9, 12, 15)]
    leg1, leg2, hyp = random.choice(triples)
    d1 = leg1 * 2
    d2 = leg2 * 2
    perim = 4 * hyp
    q["question"] = (
        f"The diagonals of a rhombus measure {d1} cm and {d2} cm.\n"
        f"Since the diagonals bisect each other at 90°, they form\n"
        f"four right-angled triangles with legs {leg1} cm and {leg2} cm.\n"
        f"Find the PERIMETER of the rhombus."
    )
    q["accepted_answers"] = [str(perim), f"{perim}cm", f"{perim} cm"]
    q["worked_solution"] = f"Side = √({leg1}² + {leg2}²) = {hyp} cm. Perimeter = 4 × {hyp} = {perim} cm."


def gen_geo_125(q):
    ang = random.randint(18, 72)
    ans = 90 - ang
    q["question"] = (
        f"Two angles are complementary (they add to 90°).\n"
        f"If one angle measures {ang}°,\n"
        f"what is the size of the other angle?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"90° − {ang}° = {ans}°."


def gen_geo_175(q):
    a = random.randint(32, 62)
    b = random.randint(45, 78)
    ans = 180 - a - b
    q["question"] = (
        f"Three angles lie along a straight line (180°).\n"
        f"They measure {a}°, x°, and {b}°.\n"
        f"Find the value of x."
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"x={ans}"]
    q["worked_solution"] = f"x = 180 − ({a} + {b}) = {ans}°."


def gen_geo_225(q):
    a = random.randint(75, 120)
    b = random.randint(65, 105)
    c = random.randint(60, 95)
    ans = 360 - a - b - c
    q["question"] = (
        f"Four angles meet at a single point (a full revolution).\n"
        f"Three of the angles measure {a}°, {b}°, and {c}°.\n"
        f"What is the size of the fourth angle?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"360° − ({a}° + {b}° + {c}°) = {ans}°."


def gen_geo_275(q):
    a = random.randint(36, 74)
    b = random.randint(40, 74)
    ans = 180 - a - b
    q["question"] = (
        f"Two interior angles of a triangle measure {a}° and {b}°.\n"
        f"What is the size of the third interior angle?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"180° − ({a}° + {b}°) = {ans}°."


def gen_geo_325(q):
    ang = random.randint(38, 82)
    ans = 180 - ang
    q["question"] = (
        f"Two parallel lines are cut by a transversal.\n"
        f"One of the acute angles formed measures {ang}°.\n"
        f"What is the size of each obtuse angle formed?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"180° − {ang}° = {ans}°."


def gen_geo_375(q):
    name, n = random.choice([
        ("pentagon", 5), ("hexagon", 6), ("heptagon", 7), ("octagon", 8), ("decagon", 10)
    ])
    ans = (n - 2) * 180
    q["question"] = (
        f"Using the formula S = 180 × (n − 2),\n"
        f"calculate the interior angle sum of a {name} ({n} sides)."
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"S = 180 × ({n} − 2) = {ans}°."


def gen_geo_425(q):
    name, n, ans = random.choice([
        ("pentagon", 5, 108), ("hexagon", 6, 120), ("octagon", 8, 135),
        ("nonagon", 9, 140), ("decagon", 10, 144), ("dodecagon", 12, 150)
    ])
    q["question"] = (
        f"Calculate the size of ONE interior angle\n"
        f"of a regular {name} ({n} equal sides and angles)."
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans} degrees", f"{ans} deg"]
    q["worked_solution"] = f"Angle sum = {(n - 2) * 180}°. Each angle = {(n - 2) * 180}° ÷ {n} = {ans}°."


def gen_geo_100(q):
    desc, answers, reason = random.choice([
        (
            "A pair of equal angles form a 'Z' shape on opposite sides\n"
            "of the transversal between the parallel lines.",
            ["alternate", "alternate angles", "alt"],
            "Angles on opposite sides of the transversal inside the parallel lines (forming a Z shape) are alternate angles.",
        ),
        (
            "A pair of equal angles form an 'F' shape in matching\n"
            "positions on the same side of the transversal.",
            ["corresponding", "corresponding angles", "corr"],
            "Angles in matching corners on the same side of the transversal (forming an F shape) are corresponding angles.",
        ),
        (
            "A pair of angles form a 'C' (or 'U') shape on the same side\n"
            "of the transversal between the parallel lines, summing to 180°.",
            [
                "co-interior", "cointerior", "co interior",
                "co-interior angles", "cointerior angles", "co interior angles",
            ],
            "Angles on the same side of the transversal between the parallel lines (forming a C/U shape, summing to 180°) are co-interior angles.",
        ),
    ])
    q["question"] = (
        f"Two parallel lines are cut by a transversal.\n"
        f"{desc}\n"
        f"Are they 'alternate', 'corresponding', or 'co-interior'?"
    )
    q["accepted_answers"] = answers
    q["worked_solution"] = reason


GENERATORS = {
    "geo_100": gen_geo_100,
    "geo_150": gen_geo_150,
    "geo_200": gen_geo_200,
    "geo_250": gen_geo_250,
    "geo_300": gen_geo_300,
    "geo_350": gen_geo_350,
    "geo_400": gen_geo_400,
    "geo_450": gen_geo_450,
    "geo_475": gen_geo_475,
    "geo_500": gen_geo_500,
    "geo_550": gen_geo_550,
    "geo_600": gen_geo_600,
    "geo_125": gen_geo_125,
    "geo_175": gen_geo_175,
    "geo_225": gen_geo_225,
    "geo_275": gen_geo_275,
    "geo_325": gen_geo_325,
    "geo_375": gen_geo_375,
    "geo_425": gen_geo_425,
}

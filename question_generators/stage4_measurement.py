"""
Dynamic Question Generators for Area, Volume & Surface Area
Corresponds to data/banks/stage4_measurement.json
"""

import math
import random


def gen_meas_100(q):
    b = random.randrange(6, 16, 2)
    h = random.randint(5, 11)
    ans = (b * h) // 2
    q["question"] = (
        f"In a right-angled triangle, perpendicular height AB = {h} cm\n"
        f"and base BC = {b} cm.\n"
        f"Calculate the area of the triangle (in cm²)."
    )
    q["accepted_answers"] = [str(ans), f"{ans}cm2", f"{ans} cm2", f"{ans}cm²"]
    q["worked_solution"] = f"Area = ½ × {b} × {h} = {ans} cm²."


def gen_meas_150(q):
    s = random.randint(3, 7)
    k = random.choice([2, 3, 4])
    ans = (s * k) ** 2
    q["question"] = (
        f"A square has a side length of {s} m.\n"
        f"A second square has a perimeter {k} times as large.\n"
        f"What is the AREA of the second square (in m²)?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}m2", f"{ans} m2", f"{ans}m²"]
    q["worked_solution"] = f"Second square side = {k} × {s} = {k * s} m. Area = {k * s}² = {ans} m²."


def gen_meas_200(q):
    d1 = random.randrange(8, 18, 2)
    d2 = random.randint(5, 13)
    ans = (d1 * d2) // 2
    q["question"] = (
        f"A kite has diagonals of length {d1} cm and {d2} cm.\n"
        f"Calculate the area of the kite (in cm²)."
    )
    q["accepted_answers"] = [str(ans), f"{ans}cm2", f"{ans} cm2", f"{ans}cm²"]
    q["worked_solution"] = f"Area = ½ × {d1} × {d2} = {ans} cm²."


def gen_meas_250(q):
    length = random.randint(6, 12)
    width = random.randint(3, 6)
    depth = random.randint(2, 3)
    ans = length * width * depth
    q["question"] = (
        f"A rectangular swimming pool is {length} m long, {width} m wide,\n"
        f"and {depth} m deep. Given that 1 m³ = 1 kilolitre (1000 L),\n"
        f"how many kilolitres (kL) of water does the full pool hold?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}kl", f"{ans} kl", f"{ans}m3", f"{ans}m³"]
    q["worked_solution"] = f"Volume = {length} × {width} × {depth} = {ans} m³ = {ans} kL."


def gen_meas_300(q):
    length = random.randint(7, 12)
    width = random.randint(4, 6)
    height = random.randint(2, 4)
    ans = 2 * (length * width + length * height + width * height)
    q["question"] = (
        f"A rectangular shipping crate is {length} m long, {width} m wide, and {height} m high.\n"
        f"What is the total surface area of the prism (in m²)?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}m2", f"{ans} m2", f"{ans}m²"]
    q["worked_solution"] = (
        f"Surface Area = 2 × ({length}×{width} + {length}×{height} + {width}×{height}) = {ans} m²."
    )


def gen_meas_350(q):
    w = random.randint(3, 5)
    l = random.randint(6, 9)
    k = random.choice([2, 3, 4])
    ans = (w * k) * (l * k)
    q["question"] = (
        f"Two similar rectangles have a scale factor of k={k}.\n"
        f"The small rectangle has a width of w={w} cm and length of l={l} cm.\n"
        f"What is the AREA of the large rectangle (in cm²)?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}cm2", f"{ans} cm2", f"{ans}cm²"]
    q["worked_solution"] = f"Large width = {w * k} cm, Large length = {l * k} cm. Area = {ans} cm²."


def gen_meas_400(q):
    gl = random.randint(10, 14)
    gw = random.randint(6, 9)
    pw = random.choice([1, 2])
    out_l = gl + 2 * pw
    out_w = gw + 2 * pw
    ans = (out_l * out_w) - (gl * gw)
    q["question"] = (
        f"A rectangular garden measures l={gl} m by w={gw} m.\n"
        f"A uniform path {pw} m wide is built all the way around\n"
        f"the OUTSIDE of the garden.\n"
        f"What is the area of the path alone (in m²)?"
    )
    q["accepted_answers"] = [str(ans), f"{ans}m2", f"{ans} m2", f"{ans}m²"]
    q["worked_solution"] = f"Outer = {out_l} × {out_w} = {out_l * out_w} m². Garden = {gl * gw} m². Path = {ans} m²."


def gen_meas_500(q):
    h = random.choice([4, 6, 8, 10])
    a = random.randint(5, 10)
    b = random.randint(a + 2, 16)
    area = (h * (a + b)) // 2
    q["question"] = (
        f"A trapezium has an area of {area} cm² and a perpendicular\n"
        f"height of {h} cm. One of its parallel sides is {a} cm long.\n"
        f"Find the length of the other parallel side (in cm)."
    )
    q["accepted_answers"] = [str(b), f"{b}cm", f"{b} cm"]
    q["worked_solution"] = (
        f"A = ½ × h × (a + b) → {area} = ½ × {h} × ({a} + b) → b = {b} cm."
    )


def gen_meas_550(q):
    area = random.randint(10, 18)
    depth = random.randint(6, 14)
    ans = area * depth
    q["question"] = (
        f"A triangular prism has a front triangular face with an area of\n"
        f"A={area} m², and a total length (depth) of d={depth} m.\n"
        f"What is the volume of the prism (in m³)?\n"
        f"(Use the formula V = A × h)"
    )
    q["accepted_answers"] = [str(ans), f"{ans}m3", f"{ans} m3", f"{ans}m³"]
    q["worked_solution"] = f"Volume = {area} × {depth} = {ans} m³."


def gen_meas_125(q):
    km_tenths = random.randint(12, 88)
    km_val = km_tenths / 10.0
    ans = km_tenths * 100
    q["question"] = f"Convert {km_val:.1f} kilometres (km) into metres (m)."
    q["accepted_answers"] = [str(ans), f"{ans}m", f"{ans} m"]
    q["worked_solution"] = f"{km_val:.1f} × 1000 = {ans} m."


def gen_meas_175(q):
    b = random.randint(7, 15)
    h = random.randint(4, 10)
    slanted = h + random.randint(2, 4)
    ans = b * h
    q["question"] = (
        f"A parallelogram has a base of {b} cm, a slanted side\n"
        f"of {slanted} cm, and a perpendicular height of {h} cm.\n"
        f"Calculate its area (in cm²)."
    )
    q["accepted_answers"] = [str(ans), f"{ans}cm2", f"{ans} cm2", f"{ans}cm²"]
    q["worked_solution"] = f"Area = base × perpendicular height = {b} × {h} = {ans} cm²."


def gen_meas_225(q):
    w = random.randint(5, 12)
    l = w + random.randint(4, 10)
    p = 2 * (l + w)
    q["question"] = (
        f"A rectangle has a perimeter of {p} cm\n"
        f"and a length of {l} cm.\n"
        f"What is the width of the rectangle (in cm)?"
    )
    q["accepted_answers"] = [str(w), f"{w}cm", f"{w} cm"]
    q["worked_solution"] = f"2w = {p} − {2 * l} = {2 * w} → w = {w} cm."


def gen_meas_275(q):
    a = random.randint(5, 11)
    b = a + random.randrange(4, 12, 2)
    h = random.choice([4, 6, 8, 10])
    ans = ((a + b) * h) // 2
    q["question"] = (
        f"A trapezium has parallel sides of {a} cm and {b} cm,\n"
        f"and a perpendicular height of {h} cm.\n"
        f"Calculate the area of the trapezium (in cm²)."
    )
    q["accepted_answers"] = [str(ans), f"{ans}cm2", f"{ans} cm2", f"{ans}cm²"]
    q["worked_solution"] = f"Area = ½ × ({a} + {b}) × {h} = {ans} cm²."


def gen_meas_325(q):
    d = random.randint(8, 24)
    ans = int(round(math.pi * d))
    q["question"] = (
        f"Calculate the circumference of a circle with a diameter\n"
        f"of {d} cm, rounded to the nearest whole number (in cm).\n"
        f"(Use C = π × d)"
    )
    q["accepted_answers"] = [str(ans), f"{ans}cm", f"{ans} cm"]
    q["worked_solution"] = f"C = π × {d} ≈ {math.pi * d:.2f} cm → {ans} cm."


def gen_meas_375(q):
    start_h = random.randint(9, 15)
    start_m = random.choice([10, 15, 20, 25, 35, 40, 45])
    dur = random.choice([95, 115, 135, 145, 165, 175, 195])
    end_h, end_m = divmod(start_h * 60 + start_m + dur, 60)
    q["question"] = (
        f"A train departs Central Station at {start_h:02d}:{start_m:02d}\n"
        f"and arrives at its destination at {end_h:02d}:{end_m:02d}.\n"
        f"How many minutes did the journey take?"
    )
    q["accepted_answers"] = [str(dur), f"{dur} mins", f"{dur} min", f"{dur} minutes"]
    q["worked_solution"] = f"Elapsed time from {start_h:02d}:{start_m:02d} to {end_h:02d}:{end_m:02d} is {dur} minutes."


def gen_meas_475(q):
    r = random.randint(3, 7)
    h = random.randint(6, 14)
    vol = math.pi * r * r * h
    ans = int(round(vol))
    ans_314 = int(round(3.14 * r * r * h))
    q["question"] = (
        f"A cylinder has a radius of {r} cm and a height of {h} cm.\n"
        f"Calculate its volume (in cm³), rounded to the nearest\n"
        f"whole number. (Use V = π × r² × h and the π button)"
    )
    accepted = [str(ans), f"{ans}cm3", f"{ans} cm3", f"{ans}cm³"]
    if ans_314 != ans:
        accepted.extend([str(ans_314), f"{ans_314}cm3", f"{ans_314} cm3", f"{ans_314}cm³"])
    q["accepted_answers"] = accepted
    q["worked_solution"] = f"V = π × {r}² × {h} ≈ {vol:.2f} cm³ → {ans} cm³."


def gen_meas_525(q):
    m2_tenths = random.randint(15, 75)
    m2_val = m2_tenths / 10.0
    ans = m2_tenths * 1000
    q["question"] = (
        f"Convert an area of {m2_val:.1f} m² into square centimetres (cm²).\n"
        f"(Remember: 1 m = 100 cm)"
    )
    q["accepted_answers"] = [str(ans), f"{ans}cm2", f"{ans} cm2"]
    q["worked_solution"] = f"1 m² = 10 000 cm². {m2_val:.1f} × 10 000 = {ans} cm²."


GENERATORS = {
    "meas_100": gen_meas_100,
    "meas_150": gen_meas_150,
    "meas_200": gen_meas_200,
    "meas_250": gen_meas_250,
    "meas_300": gen_meas_300,
    "meas_350": gen_meas_350,
    "meas_400": gen_meas_400,
    "meas_500": gen_meas_500,
    "meas_550": gen_meas_550,
    "meas_125": gen_meas_125,
    "meas_175": gen_meas_175,
    "meas_225": gen_meas_225,
    "meas_275": gen_meas_275,
    "meas_325": gen_meas_325,
    "meas_375": gen_meas_375,
    "meas_475": gen_meas_475,
    "meas_525": gen_meas_525,
}

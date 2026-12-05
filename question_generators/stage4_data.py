"""
Dynamic Question Generators for Data Analysis & Visualisation
Corresponds to data/banks/stage4_data.json
"""

import random


def gen_data_200(q):
    s1 = random.randint(8, 12)
    s2 = random.randint(13, 15)
    s3 = random.randint(16, 21)
    s4 = s3 + random.choice([2, 4, 6])
    s5 = random.randint(s4 + 2, s4 + 5)
    s6 = random.randint(s5 + 1, s5 + 5)
    med = (s3 + s4) // 2
    scrambled = [s4, s1, s5, s2, s6, s3]
    q["question"] = (
        f"Find the median of the following 6 test scores:\n"
        f"{', '.join(map(str, scrambled))}"
    )
    q["accepted_answers"] = [str(med), f"{med}.0"]
    q["worked_solution"] = (
        f"Ordered scores: {s1}, {s2}, {s3}, {s4}, {s5}, {s6}. "
        f"Middle two are {s3} and {s4}. Median = ({s3} + {s4}) ÷ 2 = {med}."
    )


def gen_data_350(q):
    combos = [
        (2, 4, 3, 5, "1.5"),
        (3, 3, 3, 5, "1.4"),
        (1, 5, 3, 5, "1.6"),
        (2, 3, 4, 5, "1.6"),
        (1, 4, 4, 6, "1.8"),
        (3, 4, 2, 4, "1.2"),
    ]
    c0, c1, c2, k, ans = random.choice(combos)
    total = c1 + 2 * c2 + k
    q["question"] = (
        f"A dot plot records the number of pets for 10 families:\n"
        f"0 pets ({c0} dots), 1 pet ({c1} dots),\n"
        f"2 pets ({c2} dots), and {k} pets (1 dot).\n"
        f"Calculate the mean number of pets per family."
    )
    q["accepted_answers"] = [ans, f"{ans}0"]
    q["worked_solution"] = (
        f"Total pets = (0 × {c0}) + (1 × {c1}) + (2 × {c2}) + ({k} × 1) = {total}. "
        f"Mean = {total} ÷ 10 = {ans}."
    )


def gen_data_450(q):
    base = random.randint(14, 22)
    n1, n2, n3, n4 = base - 4, base - 1, base + 2, base + 5
    mean_val = base + random.choice([1, 2, 3])
    total = 5 * mean_val
    known_sum = n1 + n2 + n3 + n4
    n5 = total - known_sum
    q["question"] = (
        f"A dataset containing 5 numbers has a mean of {mean_val}.\n"
        f"Four of the numbers are {n1}, {n2}, {n3}, and {n4}.\n"
        f"What is the 5th number?"
    )
    q["accepted_answers"] = [str(n5)]
    q["worked_solution"] = (
        f"Total of all 5 numbers = 5 × {mean_val} = {total}. "
        f"Sum of known 4 = {known_sum}. Missing number = {total} − {known_sum} = {n5}."
    )


def gen_data_500(q):
    n = random.choice([5, 6, 7])
    w1 = random.choice([180, 200, 220, 240])
    w2 = w1 + random.choice([10, 15, 20])
    old_tot = n * w1
    new_tot = (n + 1) * w2
    ans = new_tot - old_tot
    q["question"] = (
        f"{n} tradies have a mean daily wage of ${w1}.\n"
        f"A {n + 1}th tradie joins the crew, and the new mean daily wage\n"
        f"for all {n + 1} tradies becomes ${w2}.\n"
        f"How much does the {n + 1}th tradie earn?"
    )
    q["accepted_answers"] = [str(ans), f"${ans}", f"{ans}.00", f"${ans}.00"]
    q["worked_solution"] = (
        f"Old Total = {n} × ${w1} = ${old_tot}. New Total = {n + 1} × ${w2} = ${new_tot}. "
        f"New Tradie = ${new_tot} − ${old_tot} = ${ans}."
    )


def gen_data_550(q):
    n = random.choice([6, 8, 9])
    new_mean = random.randint(74, 85)
    diff = random.choice([4, 5, 6, 7])
    old_mean = new_mean - diff
    orig_sum = n * old_mean
    new_sum = (n - 1) * new_mean
    outlier = orig_sum - new_sum
    q["question"] = (
        f"{n} students score a mean of {old_mean} on a mathematics test.\n"
        f"When an outlier score of {outlier} is removed from the dataset,\n"
        f"what is the new mean of the remaining {n - 1} students?"
    )
    q["accepted_answers"] = [str(new_mean), f"{new_mean}.0"]
    q["worked_solution"] = (
        f"Original sum = {n} × {old_mean} = {orig_sum}. "
        f"New sum = {orig_sum} − {outlier} = {new_sum}. "
        f"New mean = {new_sum} ÷ {n - 1} = {new_mean}."
    )


def gen_data_600(q):
    a = random.randint(4, 7)
    b = random.randint(a + 1, 9)
    med = random.randint(b + 2, 13)
    d = random.randint(med + 2, 16)
    mean_val = random.randint(med + 1, med + 3)
    y = 5 * mean_val - (a + b + med + d)
    if y <= d:
        mean_val += 2
        y = 5 * mean_val - (a + b + med + d)
    q["question"] = (
        f"Five positive integers in ascending order are: {a}, {b}, x, {d}, y.\n"
        f"The median of the dataset is {med} and the mean is {mean_val}.\n"
        f"Find the value of y."
    )
    q["accepted_answers"] = [str(y)]
    q["worked_solution"] = (
        f"3rd score is median so x = {med}. Total sum = 5 × {mean_val} = {5 * mean_val}. "
        f"y = {5 * mean_val} − ({a} + {b} + {med} + {d}) = {y}."
    )


def gen_data_125(q):
    mode_val = random.randint(2, 9)
    others = [v for v in range(2, 11) if v != mode_val]
    d1, d2, d3, d4 = random.sample(others, 4)
    vals = [mode_val, mode_val, mode_val, d1, d1, d2, d3, d4]
    random.shuffle(vals)
    q["question"] = f"Find the mode of the following dataset:\n{', '.join(map(str, vals))}"
    q["accepted_answers"] = [str(mode_val)]
    q["worked_solution"] = f"The number {mode_val} appears 3 times, more frequently than any other value."


def gen_data_175(q):
    lo = random.randint(8, 15)
    hi = random.randint(28, 39)
    mids = random.sample(range(lo + 2, hi - 1), 4)
    vals = [lo, hi] + mids
    random.shuffle(vals)
    ans = hi - lo
    q["question"] = (
        f"Find the range of the following daily maximum\n"
        f"temperatures (in °C):\n"
        f"{', '.join(map(str, vals))}"
    )
    q["accepted_answers"] = [str(ans), f"{ans}°", f"{ans}°c"]
    q["worked_solution"] = f"Range = {hi} − {lo} = {ans}."


def gen_data_225(q):
    s1 = random.randint(8, 13)
    s2 = s1 + random.randint(2, 4)
    s3 = s2 + random.randint(2, 4)
    s4 = s3 + random.randint(2, 5)
    s5 = s4 + random.randint(2, 4)
    s6 = s5 + random.randint(2, 4)
    s7 = s6 + random.randint(2, 5)
    vals = [s1, s2, s3, s4, s5, s6, s7]
    random.shuffle(vals)
    q["question"] = f"Find the median of the following 7 scores:\n{', '.join(map(str, vals))}"
    q["accepted_answers"] = [str(s4)]
    q["worked_solution"] = f"Ordered: {', '.join(map(str, [s1, s2, s3, s4, s5, s6, s7]))}. Middle (4th) score = {s4}."


def gen_data_275(q):
    mean_val = random.randint(64, 84)
    step = random.choice([3, 4, 5])
    vals = [mean_val - 2 * step, mean_val - step, mean_val, mean_val + step, mean_val + 2 * step]
    random.shuffle(vals)
    q["question"] = f"Calculate the mean of these 5 test scores:\n{', '.join(map(str, vals))}"
    q["accepted_answers"] = [str(mean_val), f"{mean_val}.0"]
    q["worked_solution"] = f"Sum = {5 * mean_val}. Mean = {5 * mean_val} ÷ 5 = {mean_val}."


def gen_data_325(q):
    s1, f1, s2, f2, s3, f3, ans_s = random.choice([
        (1, 2, 2, 4, 5, 4, "3"),
        (1, 2, 2, 2, 4, 6, "3"),
        (1, 4, 2, 2, 4, 4, "2.4"),
        (1, 2, 3, 4, 5, 4, "3.4"),
        (2, 2, 3, 4, 5, 4, "3.6"),
        (1, 3, 2, 2, 5, 5, "3.2"),
    ])
    tot_s = s1 * f1 + s2 * f2 + s3 * f3
    q["question"] = (
        f"A frequency table shows quiz scores out of 5:\n"
        f"Score {s1} (freq {f1}), Score {s2} (freq {f2}), Score {s3} (freq {f3}).\n"
        f"Calculate the mean score."
    )
    q["accepted_answers"] = [ans_s, f"{ans_s}.0" if "." not in ans_s else f"{ans_s}0"]
    q["worked_solution"] = f"Total score = {tot_s}, total frequency = 10. Mean = {tot_s} ÷ 10 = {ans_s}."


def gen_data_425(q):
    m1 = random.randint(64, 78)
    diff = random.choice([5, 10, 15])
    m2 = m1 + diff
    comb = m1 + (8 * diff) // 20
    q["question"] = (
        f"Class A (12 students) has a mean test score of {m1}.\n"
        f"Class B (8 students) has a mean test score of {m2}.\n"
        f"What is the combined mean for all 20 students?"
    )
    q["accepted_answers"] = [str(comb), f"{comb}.0"]
    q["worked_solution"] = f"Total = (12 × {m1}) + (8 × {m2}) = {12 * m1 + 8 * m2}. Mean = {12 * m1 + 8 * m2} ÷ 20 = {comb}."


def gen_data_100(q):
    prompt, kind, reason = random.choice([
        (
            "A stopwatch is used to record the exact time (in seconds)\n"
            "it takes students to run 100 metres.",
            "continuous",
            "Time is measured on a continuous scale rather than counted in whole numbers, so it is continuous numerical data.",
        ),
        (
            "A teacher measures the exact height (in cm)\n"
            "of every student in a Year 7 class.",
            "continuous",
            "Height is measured on a continuous scale and can take any value in a range, so it is continuous numerical data.",
        ),
        (
            "A digital scale records the mass (in kg)\n"
            "of students' school backpacks.",
            "continuous",
            "Mass is measured rather than counted in whole units, so it is continuous numerical data.",
        ),
        (
            "A rain gauge measures the daily rainfall depth\n"
            "(in millimetres) over one month.",
            "continuous",
            "Rainfall depth is a measurement on a continuous scale, so it is continuous numerical data.",
        ),
        (
            "A coach counts the number of goals scored\n"
            "by a soccer team in each match of the season.",
            "discrete",
            "Goals are counted in whole numbers (0, 1, 2, ...), so this is discrete numerical data.",
        ),
        (
            "A survey records the number of pets owned\n"
            "by each student in a class.",
            "discrete",
            "The number of pets is counted in whole numbers only, so this is discrete numerical data.",
        ),
        (
            "A traffic monitor counts the number of cars\n"
            "parked in a school car park each morning.",
            "discrete",
            "Cars are counted in whole numbers rather than measured, so this is discrete numerical data.",
        ),
        (
            "A class survey records the number of siblings\n"
            "each student has.",
            "discrete",
            "The number of siblings can only be counted in whole numbers, so this is discrete numerical data.",
        ),
    ])
    q["question"] = f"{prompt}\nIs this numerical data 'discrete' or 'continuous'?"
    q["accepted_answers"] = [kind, f"numerical {kind}"]
    q["worked_solution"] = reason


def gen_data_150(q):
    prompt, kind, reason = random.choice([
        (
            "A survey asks customers to rate service as:\n"
            "'Poor', 'Fair', 'Good', or 'Excellent'.",
            "ordinal",
            "The categories have a natural, logical order from lowest to highest rating, so the data is ordinal.",
        ),
        (
            "A school uniform shop records T-shirt sizes as:\n"
            "'Small', 'Medium', 'Large', or 'Extra Large'.",
            "ordinal",
            "T-shirt sizes follow a natural order from smallest to largest, so the data is ordinal.",
        ),
        (
            "A swimming carnival records podium finishes as:\n"
            "'Gold', 'Silver', or 'Bronze'.",
            "ordinal",
            "Medal placings have a clear ranking order, so the data is ordinal.",
        ),
        (
            "A cinema asks viewers to rate a film as:\n"
            "'1 Star', '2 Stars', '3 Stars', '4 Stars', or '5 Stars'.",
            "ordinal",
            "Star ratings are ordered categories from lowest to highest, so the data is ordinal.",
        ),
        (
            "A survey asks students for their favourite sport:\n"
            "'Soccer', 'Basketball', 'Tennis', or 'Swimming'.",
            "nominal",
            "Sports are named categories with no natural ranking order, so the data is nominal.",
        ),
        (
            "A class records each student's eye colour:\n"
            "'Brown', 'Blue', 'Green', or 'Hazel'.",
            "nominal",
            "Eye colours are named categories without an inherent order, so the data is nominal.",
        ),
        (
            "A school records how students travel to school:\n"
            "'Bus', 'Train', 'Car', or 'Walk'.",
            "nominal",
            "Transport types are distinct labels with no logical order, so the data is nominal.",
        ),
        (
            "A canteen records students' favourite pizza:\n"
            "'Cheese', 'Pepperoni', 'Hawaiian', or 'Supreme'.",
            "nominal",
            "Pizza flavours are named categories with no natural order, so the data is nominal.",
        ),
    ])
    q["question"] = f"{prompt}\nWhat specific type of categorical data is this\n('nominal' or 'ordinal')?"
    q["accepted_answers"] = [kind, f"categorical {kind}"]
    q["worked_solution"] = reason


def gen_data_400(q):
    desc, answers, reason = random.choice([
        (
            "most of the data is clustered\n"
            "on the left with a long tail stretching out to the right.",
            ["positively skewed", "positive", "positive skew", "positively", "pos", "right skewed", "skewed right"],
            "A distribution follows the direction of its tail. A long tail to the right (higher values) is positively skewed.",
        ),
        (
            "most of the data is clustered\n"
            "on the right with a long tail stretching out to the left.",
            ["negatively skewed", "negative", "negative skew", "negatively", "neg", "left skewed", "skewed left"],
            "A distribution follows the direction of its tail. A long tail to the left (lower values) is negatively skewed.",
        ),
        (
            "the bars peak in the middle and\n"
            "mirror each other evenly on both the left and right sides.",
            ["symmetrical", "symmetric", "symmetry", "sym"],
            "When both halves mirror each other evenly around the centre, the distribution is symmetrical.",
        ),
    ])
    q["question"] = (
        f"In a frequency histogram, {desc}\n"
        f"Is this distribution 'positively skewed',\n"
        f"'negatively skewed', or 'symmetrical'?"
    )
    q["accepted_answers"] = answers
    q["worked_solution"] = reason


GENERATORS = {
    "data_100": gen_data_100,
    "data_150": gen_data_150,
    "data_200": gen_data_200,
    "data_350": gen_data_350,
    "data_400": gen_data_400,
    "data_450": gen_data_450,
    "data_500": gen_data_500,
    "data_550": gen_data_550,
    "data_600": gen_data_600,
    "data_125": gen_data_125,
    "data_175": gen_data_175,
    "data_225": gen_data_225,
    "data_275": gen_data_275,
    "data_325": gen_data_325,
    "data_425": gen_data_425,
}

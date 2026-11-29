"""Creation of the trial lists and Expyriment stimuli."""

import csv
from fractions import Fraction
from itertools import combinations

from config import CSV_FILE, DIFFERENT, EQUIVALENT, IDENTICAL


def load_fraction_images():
    """Read fractions.csv and group the four images of each fraction."""

    images = {}

    with open(CSV_FILE, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            fraction = (int(row["numerator"]), int(row["denominator"]))
            image = {
                "file": str(CSV_FILE.parent / row["file"]),
                "name": row["file"],
                "font": row["font"],
                "bar": row["bar"],
            }
            images.setdefault(fraction, []).append(image)

    return images


def make_pair_pools(fractions):
    """Create the three possible groups of fraction pairs."""

    identical = [(fraction, fraction) for fraction in fractions]
    equivalent = []
    different = []

    for fraction_1, fraction_2 in combinations(fractions, 2):
        if Fraction(*fraction_1) == Fraction(*fraction_2):
            equivalent.append((fraction_1, fraction_2))
        else:
            different.append((fraction_1, fraction_2))

    return {
        IDENTICAL: identical,
        EQUIVALENT: equivalent,
        DIFFERENT: different,
    }

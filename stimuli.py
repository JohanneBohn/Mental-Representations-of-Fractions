"""Creation of the trial lists and Expyriment stimuli."""

import csv
from collections import Counter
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


def choose_balanced_pairs(possible_pairs, number, usage, rng):
    """Choose pairs while trying to reuse every fraction equally often."""

    possible_pairs = possible_pairs.copy()
    rng.shuffle(possible_pairs)
    chosen_pairs = []

    for _ in range(number):
        possible_pairs.sort(
            key=lambda pair: usage[pair[0]] + usage[pair[1]]
        )
        pair = possible_pairs.pop(0)
        chosen_pairs.append(pair)
        usage[pair[0]] += 1
        usage[pair[1]] += 1

    return chosen_pairs


def balance_larger_fraction(trials, rng):
    """Put the larger fraction first in half of the different trials."""

    different_trials = [
        trial for trial in trials if trial["pair_type"] == DIFFERENT
    ]
    positions = ["first", "second"] * (len(different_trials) // 2)
    rng.shuffle(positions)

    for trial, larger_position in zip(different_trials, positions):
        fraction_1 = trial["fraction_1"]
        fraction_2 = trial["fraction_2"]
        first_is_larger = Fraction(*fraction_1) > Fraction(*fraction_2)

        if (larger_position == "first") != first_is_larger:
            trial["fraction_1"], trial["fraction_2"] = fraction_2, fraction_1

        trial["larger"] = larger_position

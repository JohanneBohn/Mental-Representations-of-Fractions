"""Creation of the trial lists and Expyriment stimuli."""

import csv
from collections import Counter
from fractions import Fraction
from itertools import combinations

from config import (
    BLACK,
    BLOCKS,
    CSV_FILE,
    DIFFERENT,
    DIFFERENT_RESPONSE,
    EQUIVALENT,
    FRACTION_X,
    IDENTICAL,
    IMAGE_SIZE,
    SAME,
    WHITE,
)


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


def add_images(trials, images, rng):
    """Assign the four visual versions equally often to both positions."""

    number_per_version = len(trials) // 4
    versions_1 = list(range(4)) * number_per_version
    versions_2 = list(range(4)) * number_per_version
    rng.shuffle(versions_1)
    rng.shuffle(versions_2)

    for trial, version_1, version_2 in zip(trials, versions_1, versions_2):
        trial["image_1"] = images[trial["fraction_1"]][version_1]
        trial["image_2"] = images[trial["fraction_2"]][version_2]


def build_blocks(rng):
    """Build the two blocks of 280 trials."""

    images = load_fraction_images()
    pair_pools = make_pair_pools(list(images))
    blocks = []

    for block_config in BLOCKS:
        usage = Counter()
        trials = []

        # Equivalent pairs are selected first because their pool is smaller.
        pair_type_order = [EQUIVALENT, IDENTICAL, DIFFERENT]

        for pair_type in pair_type_order:
            number = block_config["counts"][pair_type]
            pairs = choose_balanced_pairs(
                pair_pools[pair_type], number, usage, rng
            )

            correct_answer = (
                SAME
                if pair_type in block_config["same_types"]
                else DIFFERENT_RESPONSE
            )

            for fraction_1, fraction_2 in pairs:
                trials.append(
                    {
                        "pair_type": pair_type,
                        "correct_answer": correct_answer,
                        "fraction_1": fraction_1,
                        "fraction_2": fraction_2,
                        "larger": "equal",
                    }
                )

        balance_larger_fraction(trials, rng)
        rng.shuffle(trials)
        add_images(trials, images, rng)

        blocks.append(
            {
                "name": block_config["name"],
                "instructions": block_config["instructions"],
                "trials": trials,
            }
        )

    return blocks


def init_stimuli(xpy):
    """Create the stimuli that are reused during the whole experiment."""

    fixation = xpy.stimuli.FixCross(
        size=(30, 30), line_width=4, colour=BLACK
    )
    blank = xpy.stimuli.BlankScreen(colour=WHITE)
    fixation.preload()
    blank.preload()

    return {"fixation": fixation, "blank": blank}


def make_trial_stimuli(xpy, trial, experiment_version):
    """Create and preload the image stimulus or stimuli for one trial."""

    if experiment_version == 1:
        frame = xpy.stimuli.Canvas(
            size=(2 * FRACTION_X + IMAGE_SIZE, IMAGE_SIZE),
            colour=WHITE,
        )
        image_1 = xpy.stimuli.Picture(
            trial["image_1"]["file"], position=(-FRACTION_X, 0)
        )
        image_2 = xpy.stimuli.Picture(
            trial["image_2"]["file"], position=(FRACTION_X, 0)
        )
        image_1.plot(frame)
        image_2.plot(frame)
        frame.preload()
        return [frame]

    image_1 = xpy.stimuli.Picture(trial["image_1"]["file"])
    image_2 = xpy.stimuli.Picture(trial["image_2"]["file"])
    image_1.preload()
    image_2.preload()
    return [image_1, image_2]

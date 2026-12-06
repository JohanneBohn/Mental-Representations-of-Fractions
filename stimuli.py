"""Loading and creation of the Expyriment stimuli."""

import csv

from config import (
    BLACK,
    CSV_FILE,
    FRACTION_X,
    IMAGE_SIZE,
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

"""Creation of the trial lists and Expyriment stimuli."""

import csv

from config import CSV_FILE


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

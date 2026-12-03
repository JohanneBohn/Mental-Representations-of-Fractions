"""All parameters used by the fraction experiment."""

from pathlib import Path


# General settings
BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "fraction_images"
CSV_FILE = IMAGE_DIR / "fractions.csv"

EXPERIMENT_NAME = "Mental Representations of Fractions"
EXPERIMENT_VERSION = 1
DEVELOP_MODE = False


# Blocks
IDENTICAL = "identical"
EQUIVALENT = "equivalent"
DIFFERENT = "different"

SAME = "same"
DIFFERENT_RESPONSE = "different"

BLOCKS = [
    {
        "name": "literal_identity",
        "counts": {IDENTICAL: 140, EQUIVALENT: 70, DIFFERENT: 70},
        "same_types": [IDENTICAL],
        "instructions": (
            "Dans ce bloc, repondez SAME seulement si les deux fractions ont "
            "le meme numerateur et le meme denominateur.\n\n"
            "Les fractions equivalentes comptent comme DIFFERENT."
        ),
    },
    {
        "name": "numerical_equivalence",
        "counts": {IDENTICAL: 70, EQUIVALENT: 70, DIFFERENT: 140},
        "same_types": [IDENTICAL, EQUIVALENT],
        "instructions": (
            "Dans ce bloc, repondez SAME si les fractions sont identiques "
            "ou equivalentes.\n\n"
            "Repondez DIFFERENT seulement si leurs valeurs sont differentes."
        ),
    },
]


# Settings used by generate_fraction_images.py
IMAGE_SIZE = 250
DPI = 100
BACKGROUND_COLOR = "#FFFFFF"
FONT_COLOR = "#000000"
BARS = ("horizontal", "oblique")
DENOMINATORS = range(2, 19)
EXCLUDED = {10}
FILE = str(IMAGE_DIR)
CSV_NAME = "fractions.csv"

try:
    from matplotlib.font_manager import FontProperties

    FONTS = {
        "arial": (FontProperties(fname=r"C:\Windows\Fonts\arial.ttf"), 48),
        "brush": (
            FontProperties(fname=r"C:\Users\bohnj\Downloads\Brush Script.ttf"),
            56,
        ),
    }
except ModuleNotFoundError:
    FONTS = {}

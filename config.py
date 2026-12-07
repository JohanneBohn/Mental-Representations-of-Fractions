"""All parameters used by the fraction experiment."""

from pathlib import Path


# ---------------------------------------------------------------------------
# General settings
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "fraction_images"
CSV_FILE = IMAGE_DIR / "fractions.csv"

EXPERIMENT_NAME = "Mental Representations of Fractions"
EXPERIMENT_VERSION = 1  # Change to 2 to run Experiment 2
DEVELOP_MODE = False    # True opens Expyriment in a smaller test window


# ---------------------------------------------------------------------------
# Blocks
# ---------------------------------------------------------------------------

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


# ---------------------------------------------------------------------------
# Timing in milliseconds
# ---------------------------------------------------------------------------

FIXATION_MS = 300
BLANK_MS = 200
FIRST_FRACTION_MS = 200   # Experiment 2 only
SECOND_BLANK_MS = 200     # Experiment 2 only
MAX_RESPONSE_MS = 5000
ITI_MS = 200


# ---------------------------------------------------------------------------
# Display and responses
# ---------------------------------------------------------------------------

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FRACTION_X = 260
IMAGE_SIZE = 250

SAME_KEY = "s"
DIFFERENT_KEY = "d"

READY_TEXT = (
    "S = SAME     D = DIFFERENT\n\n"
    "Appuyez sur ESPACE pour commencer."
)
BREAK_TEXT = "Vous pouvez faire une pause."
END_TEXT = "L'experience est terminee. Merci pour votre participation."


# ---------------------------------------------------------------------------
# Saved data
# ---------------------------------------------------------------------------

DATA_VARIABLE_NAMES = [
    "experiment",
    "block",
    "trial",
    "pair_type",
    "correct_answer",
    "answer",
    "accuracy",
    "key",
    "rt_ms",
    "fraction_1",
    "fraction_2",
    "image_1",
    "image_2",
    "larger_position_or_order",
]


# ---------------------------------------------------------------------------
# Settings kept for generate_fraction_images.py
# ---------------------------------------------------------------------------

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
    # Matplotlib is only necessary when regenerating the PNG files.
    FONTS = {}

"""All parameters used by the fraction experiment."""

from pathlib import Path


# General settings
BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "fraction_images"
CSV_FILE = IMAGE_DIR / "fractions.csv"

EXPERIMENT_NAME = "Mental Representations of Fractions"
EXPERIMENT_VERSION = 1
DEVELOP_MODE = False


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

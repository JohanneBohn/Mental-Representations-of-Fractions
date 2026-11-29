from matplotlib.font_manager import FontProperties

# Images parameters
IMAGE_SIZE = 250
DPI = 100
BACKGROUND_COLOR = "#FFFFFF"
FONT_COLOR = "#000000"

# Bars & fonts parameters
BARS = ("horizontal", "oblique")
FONTS = {
    "arial": (FontProperties(fname=r"C:\Windows\Fonts\arial.ttf"), 48),
    "brush": (FontProperties(fname=r"C:\Users\bohnj\Downloads\Brush Script.ttf"), 56),
}

# Fractions
DENOMINATORS = range(2,19)
EXCLUDED = {10}

# Storage
FILE = "fraction_images"
CSV_NAME = "fractions.csv"
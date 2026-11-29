import csv
import os
import matplotlib.pyplot as plt

from matplotlib.font_manager import FontProperties

from config import IMAGE_SIZE, DPI, BACKGROUND_COLOR, FONT_COLOR, BARS, FONTS, DENOMINATORS, EXCLUDED, FILE, CSV_NAME

def draw_fraction(n, d, font, bar, path):
    # Generates a picture of fraction according to the parameters given.
    side = IMAGE_SIZE/DPI
    fig = plt.figure(figsize=(side, side), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off(); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    prop, size = FONTS[font]
    kw = dict(fontproperties=prop, fontsize=size, va="center")
    if bar == "horizontal":
        ax.text(0.5, 0.70, str(n), ha="center", **kw)
        ax.text(0.5, 0.30, str(d), ha="center", **kw)
        ax.plot([0.30, 0.70], [0.50, 0.50], color=FONT_COLOR, lw=3)
    elif bar == "oblique":
        ax.text(0.435, 0.63, str(n), ha="right", **kw)
        ax.text(0.565, 0.37, str(d), ha="left", **kw)
        ax.plot([0.44, 0.58], [0.305, 0.745], color=FONT_COLOR, lw=3)
    fig.savefig(path, facecolor=BACKGROUND_COLOR)
    plt.close(fig)

os.makedirs(FILE, exist_ok="True")
with open(os.path.join(FILE, CSV_NAME), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["file", "numerator", "denominator", "value", "font", "bar"])
    for d in DENOMINATORS:
        if d in EXCLUDED:
            continue
        for n in range(1, d):
            for font in FONTS:
                for bar in BARS:
                    name = f"{n}_{d}_{font}_{bar}.png"
                    draw_fraction(n, d, font, bar, os.path.join(FILE, name))
                    w.writerow([name, n, d, round(n / d, 4), font, bar])


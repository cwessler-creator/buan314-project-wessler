"""Figure style for the whole project: one look and one fixed color per category.

Every figure script loads it:

    from figure_style import COLORS, apply_style, save_figure
    apply_style()
    ...
    ax.bar(x, y, color=COLORS["period"]["2019"])
    save_figure(fig, "10_my_figure")      # writes output/figures/10_my_figure.png and .pdf

Run it directly (python3 scripts/figure_style.py) to:
- write the colors for the HTML report: docs/figure_colors.json and docs/figure_colors.css
  (the HTML report keeps its CSS inside the page, so copy the CSS variables from that file into it);
- check the palette under simulated color-vision deficiency, saved in output/tables/figure_palette_check.csv;
- draw a sample of every category in its color: output/figures/00_style_sample.png and .pdf.

Colors come from the Okabe-Ito and Paul Tol palettes, which were designed to stay distinguishable for
people with color-vision deficiency. Each category has its own color, used everywhere. The light colors
(bad day "No", thirds "Fewest") are faint against white on their own, so bars, areas and markers get a dark
edge (patch.force_edgecolor below); use the darker colors for thin lines.
"""
import json
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "output" / "figures"

# One fixed color per category (variable -> category -> hex). Order = order in legends.
COLORS = {
    "period": {"2019": "#0072B2",                      # Okabe-Ito blue
               "June 2021-July 2022": "#D55E00"},      # Okabe-Ito vermillion
    "bad_day": {"Yes: 30% or more late": "#882255",    # Tol wine
                "No": "#BBBBBB"},                      # Tol pale grey
    "thirds": {"Fewest": "#88CCEE",                    # Tol cyan (light)
               "Middle": "#228833",                    # Tol green (medium)
               "Most": "#114411"},                     # dark green: light to dark follows the order
}
TITLES = {"period": "Period", "bad_day": "Bad day", "thirds": "Thirds of the airport's own days by scheduled departures"}
NEUTRAL = {"text": "#222222", "grid": "#E5E5E5", "edge": "#444444", "background": "#FFFFFF"}
MIN_DELTA_E = 15  # smallest CIEDE2000 color difference allowed between categories of one variable


REPORT_WIDTH = 6.5  # inches: the text width of the LaTeX report
SLIDE_AREA = (4.55, 2.7)  # inches: the space for a figure on a 4:3 beamer slide (scripts/19_slides.py), so
                          # slide versions drawn at this size show their text at its true point size
SIZES = {
    # slide: figures drawn at 10 inches wide for slides
    "slide": {"font.size": 16, "axes.titlesize": 20, "axes.labelsize": 17, "xtick.labelsize": 15, "ytick.labelsize": 15,
              "legend.fontsize": 15, "legend.title_fontsize": 15, "figure.titlesize": 22},
    # report: figures drawn at 6.5 inches wide; the same proportions, so text is about 16-20 pt when the
    # figure fills a 13-inch slide
    "report": {"font.size": 10, "axes.titlesize": 11, "axes.labelsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 9,
               "legend.fontsize": 9, "legend.title_fontsize": 9, "figure.titlesize": 11.5},
}


def apply_style(size="slide"):
    """White background, light gridlines, text sized for slides (size="slide", 10 inches wide)
    or for the 6.5-inch report width (size="report")."""
    plt.rcParams.update({
        "figure.figsize": (10, 6), "figure.dpi": 100, "savefig.dpi": 200,
        "figure.facecolor": NEUTRAL["background"], "axes.facecolor": NEUTRAL["background"],
        "savefig.facecolor": NEUTRAL["background"], "savefig.bbox": "tight",
        "font.family": "DejaVu Sans", **SIZES[size], "axes.titleweight": "bold", "axes.titlelocation": "left",
        "text.color": NEUTRAL["text"], "axes.labelcolor": NEUTRAL["text"],
        "xtick.color": NEUTRAL["text"], "ytick.color": NEUTRAL["text"],
        "axes.edgecolor": NEUTRAL["edge"], "axes.linewidth": 1.0,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": NEUTRAL["grid"], "grid.linewidth": 1.0, "axes.axisbelow": True,
        "legend.frameon": False, "lines.linewidth": 2.5, "lines.markersize": 8,
        "patch.edgecolor": NEUTRAL["edge"], "patch.linewidth": 0.8, "patch.force_edgecolor": True,
    })


def save_figure(fig, name):
    FIGURES.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(FIGURES / f"{name}.{ext}")
    plt.close(fig)
    print(f"Wrote output/figures/{name}.png and .pdf")


# ---- color-vision checks -------------------------------------------------------------------
# Machado, Oliveira and Fernandes (2009) simulation matrices at full severity, applied in linear RGB.
CVD = {
    "protanopia": np.array([[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]]),
    "deuteranopia": np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]),
    "tritanopia": np.array([[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]),
}


def _lin(hex_):
    c = np.array([int(hex_[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _lab(lin):
    lin = np.clip(lin, 0, 1)
    xyz = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]) @ lin
    xyz = xyz / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def _de2000(l1, l2):
    L1, a1, b1 = l1
    L2, a2, b2 = l2
    C1, C2 = np.hypot(a1, b1), np.hypot(a2, b2)
    G = 0.5 * (1 - np.sqrt(((C1 + C2) / 2) ** 7 / (((C1 + C2) / 2) ** 7 + 25 ** 7)))
    a1p, a2p = (1 + G) * a1, (1 + G) * a2
    C1p, C2p = np.hypot(a1p, b1), np.hypot(a2p, b2)
    h1p, h2p = np.degrees(np.arctan2(b1, a1p)) % 360, np.degrees(np.arctan2(b2, a2p)) % 360
    dLp, dCp = L2 - L1, C2p - C1p
    dh = h2p - h1p
    dh = 0 if C1p * C2p == 0 else (dh - 360 if dh > 180 else dh + 360 if dh < -180 else dh)
    dHp = 2 * np.sqrt(C1p * C2p) * np.sin(np.radians(dh / 2))
    Lbp, Cbp = (L1 + L2) / 2, (C1p + C2p) / 2
    hbp = h1p + h2p if C1p * C2p == 0 else ((h1p + h2p + 360) / 2 if abs(h1p - h2p) > 180 else (h1p + h2p) / 2)
    T = 1 - 0.17 * np.cos(np.radians(hbp - 30)) + 0.24 * np.cos(np.radians(2 * hbp)) + 0.32 * np.cos(np.radians(3 * hbp + 6)) - 0.20 * np.cos(np.radians(4 * hbp - 63))
    SL = 1 + 0.015 * (Lbp - 50) ** 2 / np.sqrt(20 + (Lbp - 50) ** 2)
    SC, SH = 1 + 0.045 * Cbp, 1 + 0.015 * Cbp * T
    RT = -2 * np.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7)) * np.sin(np.radians(60 * np.exp(-(((hbp - 275) / 25) ** 2))))
    return float(np.sqrt((dLp / SL) ** 2 + (dCp / SC) ** 2 + (dHp / SH) ** 2 + RT * (dCp / SC) * (dHp / SH)))


def _view(hex_, vision):
    lin = _lin(hex_)
    if vision == "grayscale":
        y = float(np.array([0.2126, 0.7152, 0.0722]) @ lin)
        return np.array([y, y, y])
    return lin if vision == "normal" else CVD[vision] @ lin


def palette_check():
    """Smallest CIEDE2000 difference between the categories of each variable, under each kind of vision."""
    rows = []
    for var, cats in COLORS.items():
        for (n1, c1), (n2, c2) in combinations(cats.items(), 2):
            for vision in ["normal", "protanopia", "deuteranopia", "tritanopia", "grayscale"]:
                de = _de2000(_lab(_view(c1, vision)), _lab(_view(c2, vision)))
                rows.append({"variable": var, "category_1": n1, "category_2": n2, "vision": vision, "delta_e_2000": round(de, 1),
                             "passes": "yes" if de >= MIN_DELTA_E or vision == "grayscale" else "NO"})
    return rows


def _contrast(hex_):
    y = float(np.array([0.2126, 0.7152, 0.0722]) @ _lin(hex_))
    return (1.0 + 0.05) / (y + 0.05)


def main():
    import pandas as pd
    # colors for the HTML report
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "figure_colors.json").write_text(json.dumps({"colors": COLORS, "neutral": NEUTRAL}, indent=2) + "\n")
    css = ["/* Generated by scripts/figure_style.py. Copy these variables into the <style> of docs/index.html. */", ":root {"]
    slug = lambda s: "".join(ch if ch.isalnum() else "-" for ch in s.lower()).strip("-").replace("--", "-")
    for var, cats in COLORS.items():
        for cat, hex_ in cats.items():
            css.append(f"  --color-{slug(var)}-{slug(cat)}: {hex_};  /* {TITLES[var]}: {cat} */")
    for k, v in NEUTRAL.items():
        css.append(f"  --color-{k}: {v};")
    css.append("}")
    (ROOT / "docs" / "figure_colors.css").write_text("\n".join(css) + "\n")
    print("Wrote docs/figure_colors.json and docs/figure_colors.css")

    # color-vision check
    check = pd.DataFrame(palette_check())
    (ROOT / "output" / "tables").mkdir(parents=True, exist_ok=True)
    check.to_csv(ROOT / "output" / "tables" / "figure_palette_check.csv", index=False)
    print(check.pivot_table(index=["variable", "category_1", "category_2"], columns="vision", values="delta_e_2000")
          .reindex(columns=["normal", "protanopia", "deuteranopia", "tritanopia", "grayscale"]).to_string())
    fails = check[check.passes == "NO"]
    print(f"Pairs below delta E {MIN_DELTA_E} under any color-vision deficiency: {len(fails)}")
    for var, cats in COLORS.items():
        for cat, hex_ in cats.items():
            print(f"  contrast with white, {var} / {cat} ({hex_}): {_contrast(hex_):.2f} to 1")

    # sample figure: every category in its color, with its simulated look
    apply_style()
    visions = ["normal", "protanopia", "deuteranopia", "tritanopia"]
    fig, axes = plt.subplots(1, len(COLORS), figsize=(18, 7), gridspec_kw={"width_ratios": [len(c) for c in COLORS.values()]})
    for ax, (var, cats) in zip(axes, COLORS.items()):
        for i, (cat, hex_) in enumerate(cats.items()):
            for j, vision in enumerate(visions):
                lin = np.clip(_view(hex_, vision), 0, 1)
                rgb = np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * lin ** (1 / 2.4) - 0.055)
                ax.bar(i, 1, bottom=len(visions) - 1 - j, color=rgb, width=0.85)
            ax.text(i, len(visions) + 0.1, hex_, ha="center", va="bottom", fontsize=13)
        ax.set_xticks(range(len(cats)), ["\n".join(c.replace(" 2021-", " 2021-\n").split(": ")) for c in cats], fontsize=14)
        ax.set_yticks([len(visions) - 1 - j + 0.5 for j in range(len(visions))],
                      ["As designed", "Protanopia", "Deuteranopia", "Tritanopia"] if ax is axes[0] else [""] * len(visions))
        ax.set_ylim(0, len(visions) + 0.6)
        ax.grid(False)
        ax.set_title(TITLES[var] if var != "thirds" else "Thirds of each airport's days\nby scheduled departures", fontsize=17)
    fig.suptitle("Project colors: each category in its fixed color, and how it looks with color-vision deficiency",
                 x=0.01, y=1.08, ha="left")
    fig.subplots_adjust(wspace=0.25)
    save_figure(fig, "00_style_sample")


if __name__ == "__main__":
    main()

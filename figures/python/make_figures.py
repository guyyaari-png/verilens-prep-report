"""make_figures.py: building the report's four data charts in Python (matplotlib).

The data comes from the report itself (planned values, not measurements).
Output: vector PDFs in figures/py/, which the chapters load with \\includegraphics.
Run from the project root:  python figures/python/make_figures.py
Colours are the template's (my-template.cls), and the font is Heebo from fonts/.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Patch
try:
    from bidi.algorithm import get_display
except ImportError:  # only needed for matplotlib < 3.10
    get_display = None

_NATIVE_BIDI = tuple(int(x) for x in matplotlib.__version__.split(".")[:2]) >= (3, 10)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "figures" / "py"
OUT.mkdir(parents=True, exist_ok=True)

for f in (ROOT / "fonts").glob("Heebo-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({
    "font.family": "Heebo", "font.size": 9, "axes.edgecolor": "#1F2A44",
    "axes.labelcolor": "#1F2A44", "xtick.color": "#1F2A44", "ytick.color": "#1F2A44",
    "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42,
})

# Template colours (my-template.cls)
INK, ACC, ACC2 = "#1F2A44", "#0B6E99", "#C2410C"
OKC, MIDC, BADC = "#2E7D32", "#F2B705", "#C62828"


def he(s: str) -> str:
    """Hebrew text for matplotlib.

    Since 3.10 matplotlib lays out right-to-left text itself (via libraqm), so the
    string is passed as is. On an older matplotlib without that support, the
    python-bidi fallback puts it into visual order.
    """
    return s if _NATIVE_BIDI else get_display(s)


def tint(hex_colour: str, amount: float) -> str:
    """Mix a colour with white, like acc!55 in xcolor."""
    h = hex_colour.lstrip("#")
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    mixed = [round(c * amount + 255 * (1 - amount)) for c in rgb]
    return "#" + "".join(f"{c:02X}" for c in mixed)


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(OUT / f"{name}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


# 1. Planned score distribution (chapter 8, figure 8.4)
def fig_dist():
    centres = [5, 15, 25, 35, 45, 55, 65, 75, 85, 95]
    real = [45, 30, 13, 5, 2.5, 1.5, 1, 1, 0.6, 0.4]
    synth = [0.5, 0.5, 1, 1, 1, 1.5, 1.5, 2, 16, 75]
    fig, ax = plt.subplots(figsize=(6.3, 2.7))
    ax.axvspan(-2, 30, color=tint(OKC, 0.08), lw=0)
    ax.axvspan(30, 80, color=tint(MIDC, 0.14), lw=0)
    ax.axvspan(80, 102, color=tint(BADC, 0.08), lw=0)
    w = 3.6
    ax.bar([c - w / 2 for c in centres], real, w, color=tint(ACC, 0.55), edgecolor=ACC, lw=0.6)
    ax.bar([c + w / 2 for c in centres], synth, w, color=tint(ACC2, 0.75), edgecolor=ACC2, lw=0.6)
    for x, t in [(14, "״מאומת״"), (55, "״לא ודאי״"), (91, "״חשד גבוה״")]:
        ax.text(x, 80, he(t), ha="center", va="center", fontsize=8)
    ax.set_xlim(-2, 102); ax.set_ylim(0, 86)
    ax.set_xlabel(he("ציון VeriLens")); ax.set_ylabel(he("% מכל סוג"))
    ax.legend(handles=[Patch(facecolor=tint(ACC, 0.55), edgecolor=ACC, label=he("תמונות אמיתיות")),
                       Patch(facecolor=tint(ACC2, 0.75), edgecolor=ACC2, label=he("תמונות סינתטיות"))],
              loc="upper center", bbox_to_anchor=(0.5, 0.9), ncol=2, frameon=False, fontsize=8)
    save(fig, "fig-dist")


# 2. Target ROC curve (chapter 10)
def fig_roc():
    import numpy as np
    from scipy.interpolate import PchipInterpolator
    tx = [0, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3]
    ty = [0.5, 0.8, 0.87, 0.915, 0.95, 0.975, 0.99, 0.995]
    sx = [0, 0.05, 0.1, 0.2, 0.3]
    sy = [0.5, 0.56, 0.61, 0.69, 0.76]
    xs = np.linspace(0, 0.3, 300)
    fig, ax = plt.subplots(figsize=(4.2, 3.5))
    ax.add_patch(plt.Rectangle((0, 0.9), 0.02, 0.1, color=tint(OKC, 0.2), lw=0))
    ax.plot(xs, PchipInterpolator(tx, ty)(xs), color=ACC2, lw=2.2, label=he("יעד VeriLens, משוקלל"))
    ax.plot(xs, PchipInterpolator(sx, sy)(xs), color="gray", lw=1.4, ls="--", label=he("גלאי בודד בתנאי שטח"))
    ax.plot([0, 0.3], [0, 0.3], color=tint(INK, 0.4), lw=0.7)
    ax.annotate(he("אזור היעד"), xy=(0.02, 0.95), xytext=(0.06, 0.86), fontsize=8, color="#1B4D1E",
                arrowprops=dict(arrowstyle="-", color="#1B4D1E", lw=0.8))
    ax.set_xlim(0, 0.3); ax.set_ylim(0.5, 1)
    ax.set_xticks([0.02, 0.1, 0.2, 0.3], ["2%", "10%", "20%", "30%"])
    ax.set_yticks([0.5, 0.6, 0.7, 0.8, 0.9, 1], ["50%", "60%", "70%", "80%", "90%", "100%"])
    ax.set_xlabel("FPR"); ax.set_ylabel("TPR")
    ax.grid(color="#E5E5E5", lw=0.6)
    ax.legend(loc="lower right", fontsize=8)
    save(fig, "fig-roc")


# 3. Budget split (chapter 12): thousands of NIS
def fig_budget():
    parts = [(6930, ACC, "כוח אדם: 72%"), (840, tint(ACC, 0.55), "מחשוב ונתונים: 9%"),
             (660, tint(ACC, 0.25), "משפט, אבטחה, תקן ותפעול: 7%"), (1170, ACC2, "רזרבה ועיגול: 12%")]
    fig, ax = plt.subplots(figsize=(6.6, 1.25))
    left = 0
    for v, c, lab in parts:
        ax.barh(0, v, left=left, color=c, edgecolor="white", height=0.6, label=he(lab))
        left += v
    ax.set_xlim(0, 9600); ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel(he("אלפי ₪"), fontsize=8)
    ax.tick_params(axis="x", labelsize=8)
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles[::-1], labels[::-1], loc="lower center", bbox_to_anchor=(0.5, 1.02),
              ncol=4, frameon=False, fontsize=7.5)
    save(fig, "fig-budget")


# 4. Weighted score of the alternatives (chapter 7)
def fig_altscore():
    rows = [("ג׳ בדיקה אנושית", 54, tint(ACC, 0.35), ACC), ("א׳ גלאי בלבד", 68, tint(ACC, 0.35), ACC),
            ("ב׳ מקור בלבד", 70, tint(ACC, 0.35), ACC), ("ד׳ היברידי, נבחר", 84, ACC2, ACC2)]
    fig, ax = plt.subplots(figsize=(5.6, 2.3))
    for i, (lab, v, fc, ec) in enumerate(rows):
        ax.barh(i, v, color=fc, edgecolor=ec, height=0.55)
        ax.text(v + 1.2, i, str(v), va="center", fontsize=9)
    ax.set_yticks(range(len(rows)), [he(r[0]) for r in rows], fontsize=9)
    ax.set_xlim(0, 100)
    ax.set_xlabel(he("ציון משוקלל, מתוך 100"))
    ax.xaxis.grid(color="#E5E5E5", lw=0.6); ax.set_axisbelow(True)
    save(fig, "fig-altscore")


if __name__ == "__main__":
    fig_dist(); fig_roc(); fig_budget(); fig_altscore()
    print("Wrote:", ", ".join(sorted(p.name for p in OUT.glob("*.pdf"))))

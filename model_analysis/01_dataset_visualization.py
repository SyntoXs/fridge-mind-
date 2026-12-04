from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, LogLocator

# Paths
ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"
FIGURES = ROOT / "figures"

FIGURES.mkdir(exist_ok=True)

# Read real dataset statistics
df = pd.read_csv(
    REPORTS / "training_class_comparison.csv"
)

# Class order
class_order = [
    "apple", "banana", "tomato",
    "potato", "carrot", "broccoli",
    "egg", "milk", "cheese"
]

df = df.set_index("Class").loc[class_order].reset_index()

# FridgeMind presentation theme
BACKGROUND = "#FCFAF4"
V1_COLOR = "#FFC099"
V2_COLOR = "#DB4A2B"
TEXT_COLOR = "#382D27"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "text.color": TEXT_COLOR,
    "axes.labelcolor": TEXT_COLOR,
    "xtick.color": TEXT_COLOR,
    "ytick.color": TEXT_COLOR
})

# Create figure
fig, ax = plt.subplots(figsize=(13, 8))

fig.patch.set_facecolor(BACKGROUND)
ax.set_facecolor(BACKGROUND)

y = np.arange(len(df))
height = 0.34

# Grouped horizontal bars
bars_v1 = ax.barh(
    y - height / 2,
    df["V1"],
    height,
    color=V1_COLOR,
    label="V1 - Original Dataset"
)

bars_v2 = ax.barh(
    y + height / 2,
    df["V2"],
    height,
    color=V2_COLOR,
    label="V2 - Improved Dataset"
)

# Logarithmic scale
ax.set_xscale("log")
ax.set_xlim(10, 60000)

ax.xaxis.set_major_locator(
    LogLocator(base=10)
)

ax.xaxis.set_major_formatter(
    FuncFormatter(lambda x, _: f"{x:,.0f}")
)

# Class labels
ax.set_yticks(y)
ax.set_yticklabels(df["Class"].str.title())
ax.invert_yaxis()

# Value labels
ax.bar_label(
    bars_v1,
    labels=[f"{v:,}" for v in df["V1"]],
    padding=5,
    fontsize=10
)

ax.bar_label(
    bars_v2,
    labels=[f"{v:,}" for v in df["V2"]],
    padding=5,
    fontsize=10
)

# Titles
fig.suptitle(
    "Training Dataset - Class Distribution",
    fontsize=23,
    fontweight="bold",
    y=0.96
)

ax.set_title(
    "YOLO11n | Original vs. Improved Dataset",
    fontsize=13,
    pad=18
)

ax.set_xlabel(
    "Number of Annotated Objects (Log Scale)",
    labelpad=12
)

# Grid and legend
ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

ax.legend(
    loc="lower right",
    frameon=False
)

# Remove unnecessary borders
for spine in ax.spines.values():
    spine.set_visible(False)

# Source information
fig.text(
    0.5,
    0.025,
    "Source: FridgeMind training dataset annotations",
    ha="center",
    fontsize=10,
    color="#75665D"
)

plt.tight_layout(rect=[0, 0.06, 1, 0.91])

# Export high-resolution chart
output = FIGURES / "01_class_distribution.png"

plt.savefig(
    output,
    dpi=300,
    bbox_inches="tight",
    facecolor=BACKGROUND
)

print(f"Chart saved to: {output}")

plt.show()
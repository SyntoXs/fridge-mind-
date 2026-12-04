from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

# Output directories
ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"

FIGURES.mkdir(exist_ok=True)
REPORTS.mkdir(exist_ok=True)

# Historical common test results
# Source: README_CV.md
data = {
    "Class": [
        "Apple",
        "Banana",
        "Tomato",
        "Potato",
        "Carrot",
        "Broccoli",
        "Egg",
        "Milk",
        "Cheese"
    ],
    "V1": [
        13.50, 8.26, 6.83,
        91.60, 3.92, 93.70,
        6.63, 5.38, 4.52
    ],
    "V2": [
        66.20, 29.60, 0.98,
        90.50, 18.20, 89.80,
        2.83, 38.70, 37.70
    ]
}

df = pd.DataFrame(data)

# Calculate percentage-point differences
df["Difference_pp"] = (
    df["V2"] - df["V1"]
).round(2)

# Export numerical results
df.to_csv(
    REPORTS / "class_performance_comparison.csv",
    index=False
)

# Presentation theme
BACKGROUND = "#FCFAF4"
V1_COLOR = "#FFC099"
V2_COLOR = "#DB4A2B"
TEXT_COLOR = "#382D27"
LINE_COLOR = "#B8AAA0"
POSITIVE_COLOR = "#39734C"
NEGATIVE_COLOR = "#B83B32"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "text.color": TEXT_COLOR,
    "axes.labelcolor": TEXT_COLOR,
    "xtick.color": TEXT_COLOR,
    "ytick.color": TEXT_COLOR
})

# Create figure
fig, ax = plt.subplots(figsize=(16, 11))

fig.patch.set_facecolor(BACKGROUND)
ax.set_facecolor(BACKGROUND)

y = np.arange(len(df))

# Draw connecting lines
for i in range(len(df)):

    ax.plot(
        [df.loc[i, "V1"], df.loc[i, "V2"]],
        [y[i], y[i]],
        color=LINE_COLOR,
        linewidth=2.5,
        zorder=1
    )

# V1 performance points
ax.scatter(
    df["V1"],
    y,
    s=150,
    color=V1_COLOR,
    edgecolor="#B88B70",
    linewidth=1,
    label="V1 - Initial Model",
    zorder=3
)

# V2 performance points
ax.scatter(
    df["V2"],
    y,
    s=110,
    color=V2_COLOR,
    edgecolor="white",
    linewidth=0.8,
    label="V2 - Fine-Tuned Model",
    zorder=4
)

# Add numerical AP values
for i in range(len(df)):

    v1 = df.loc[i, "V1"]
    v2 = df.loc[i, "V2"]

    ax.annotate(
        f"{v1:.2f}%",
        (v1, y[i]),
        xytext=(0, 9),
        textcoords="offset points",
        ha="center",
        va="bottom",
        fontsize=10,
        color=TEXT_COLOR
    )

    ax.annotate(
        f"{v2:.2f}%",
        (v2, y[i]),
        xytext=(0, -9),
        textcoords="offset points",
        ha="center",
        va="top",
        fontsize=10,
        fontweight="bold",
        color=V2_COLOR
    )

# Add performance delta column
for i, difference in enumerate(df["Difference_pp"]):

    color = (
        POSITIVE_COLOR
        if difference >= 0
        else NEGATIVE_COLOR
    )

    ax.text(
        1.08,
        y[i],
        f"{difference:+.2f}",
        transform=ax.get_yaxis_transform(),
        ha="center",
        va="center",
        fontsize=13,
        fontweight="bold",
        color=color
    )

# Delta column heading
ax.text(
    1.08,
    1.035,
    "Delta (pp)",
    transform=ax.transAxes,
    ha="center",
    fontsize=13,
    fontweight="bold"
)

# Axis formatting
ax.set_yticks(y)

ax.set_yticklabels(
    df["Class"],
    fontsize=13,
    fontweight="bold"
)

ax.set_ylim(-0.65, len(df) - 0.35)
ax.invert_yaxis()

ax.set_xlim(0, 100)
ax.set_xticks(np.arange(0, 101, 20))

ax.xaxis.set_major_formatter(
    PercentFormatter(100)
)

ax.set_xlabel(
    "Average Precision at IoU 0.50 (AP@50)",
    fontsize=13,
    labelpad=12
)

ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)
ax.tick_params(axis="y", length=0, pad=10)

# Remove unnecessary borders
for spine in ["top", "right", "left"]:
    ax.spines[spine].set_visible(False)

ax.spines["bottom"].set_color("#C8BDB3")

# Main title
fig.suptitle(
    "YOLO11n - Class-Level Performance Analysis",
    fontsize=24,
    fontweight="bold",
    y=0.97
)

# Subtitle
fig.text(
    0.5,
    0.91,
    "Common Test Set | 348 Images | 1,076 Annotated Objects",
    ha="center",
    fontsize=14
)

# Legend
handles, labels = ax.get_legend_handles_labels()

fig.legend(
    handles,
    labels,
    loc="upper center",
    bbox_to_anchor=(0.5, 0.875),
    ncol=2,
    frameon=False,
    fontsize=12
)

# Methodology notes
fig.text(
    0.5,
    0.065,
    "pp = percentage points | Positive delta indicates improved AP@50",
    ha="center",
    fontsize=10,
    color="#75665D"
)

fig.text(
    0.5,
    0.035,
    "Source: FridgeMind CV Evaluation Report (README_CV.md)",
    ha="center",
    fontsize=10,
    color="#75665D"
)

# Improved layout
fig.subplots_adjust(
    left=0.13,
    right=0.85,
    top=0.80,
    bottom=0.18
)

# Save chart
output = FIGURES / "04_class_performance.png"

plt.savefig(
    output,
    dpi=300,
    bbox_inches="tight",
    facecolor=BACKGROUND
)

# Print analysis
print("\nCLASS-LEVEL PERFORMANCE ANALYSIS")
print("=" * 65)

print(df.to_string(index=False))

improved = df[df["Difference_pp"] > 0]
declined = df[df["Difference_pp"] < 0]

best = df.loc[df["Difference_pp"].idxmax()]
worst = df.loc[df["Difference_pp"].idxmin()]

print("\nPERFORMANCE SUMMARY")
print("=" * 65)

print(f"Improved classes: {len(improved)} / {len(df)}")
print(f"Declined classes: {len(declined)} / {len(df)}")

print(
    f"Largest improvement: "
    f"{best['Class']} ({best['Difference_pp']:+.2f} pp)"
)

print(
    f"Largest decline: "
    f"{worst['Class']} ({worst['Difference_pp']:+.2f} pp)"
)

print(f"\nChart saved to: {output}")

plt.show()
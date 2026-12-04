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
# Source: README_CV.md - Section 6
data = {
    "Metric": [
        "Precision",
        "Recall",
        "mAP@50",
        "mAP@50-95"
    ],
    "V1": [67.1, 24.7, 26.0, 19.2],
    "V2": [36.1, 46.3, 41.6, 28.7]
}

df = pd.DataFrame(data)

# Calculate percentage-point differences
df["Difference_pp"] = (
    df["V2"] - df["V1"]
).round(1)

# Export numerical results
df.to_csv(
    REPORTS / "model_performance_comparison.csv",
    index=False
)

# Presentation theme
BACKGROUND = "#FCFAF4"
V1_COLOR = "#FFC099"
V2_COLOR = "#DB4A2B"
TEXT_COLOR = "#382D27"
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
fig, ax = plt.subplots(figsize=(14, 8))

fig.patch.set_facecolor(BACKGROUND)
ax.set_facecolor(BACKGROUND)

x = np.arange(len(df))
width = 0.32

# Grouped bars
bars_v1 = ax.bar(
    x - width / 2,
    df["V1"],
    width,
    color=V1_COLOR,
    label="V1 - Initial Model"
)

bars_v2 = ax.bar(
    x + width / 2,
    df["V2"],
    width,
    color=V2_COLOR,
    label="V2 - Fine-Tuned Model"
)

# Add percentage labels
for bars in [bars_v1, bars_v2]:

    for bar in bars:

        height = bar.get_height()

        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height + 1.5,
            f"{height:.1f}%",
            ha="center",
            va="bottom",
            fontsize=13,
            fontweight="bold"
        )

# Add performance differences
for i, difference in enumerate(df["Difference_pp"]):

    color = (
        POSITIVE_COLOR
        if difference >= 0
        else NEGATIVE_COLOR
    )

    ax.text(
        x[i],
        -0.13,
        f"{difference:+.1f} pp",
        transform=ax.get_xaxis_transform(),
        ha="center",
        fontsize=13,
        fontweight="bold",
        color=color
    )

# Axis formatting
ax.set_xticks(x)
ax.set_xticklabels(
    df["Metric"],
    fontsize=13,
    fontweight="bold"
)

ax.set_ylabel("Performance (%)")
ax.set_ylim(0, 100)
ax.set_yticks(np.arange(0, 101, 20))

ax.yaxis.set_major_formatter(
    PercentFormatter(100)
)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

# Remove unnecessary borders
for spine in ["top", "right", "left"]:
    ax.spines[spine].set_visible(False)

ax.spines["bottom"].set_color("#C8BDB3")

# Title
fig.suptitle(
    "YOLO11n - Model Performance Comparison",
    fontsize=24,
    fontweight="bold",
    y=0.96
)

ax.set_title(
    "Common Test Set | 348 Images | 1,076 Annotated Objects",
    fontsize=14,
    pad=25
)

ax.legend(
    loc="upper right",
    frameon=False,
    fontsize=12
)

# Methodology notes
fig.text(
    0.5,
    0.065,
    "pp = percentage points | "
    "Precision and recall at respective evaluation operating points",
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

plt.tight_layout(
    rect=[0, 0.15, 1, 0.89]
)

# Save chart
output = FIGURES / "03_model_comparison.png"

plt.savefig(
    output,
    dpi=300,
    bbox_inches="tight",
    facecolor=BACKGROUND
)

# Print results
print("\nMODEL PERFORMANCE COMPARISON")
print("=" * 65)
print(df.to_string(index=False))

print(f"\nChart saved to: {output}")

plt.show()
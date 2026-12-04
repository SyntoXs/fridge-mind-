from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter

# Paths


ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"

FIGURES.mkdir(exist_ok=True)
REPORTS.mkdir(exist_ok=True)

DATA = ROOT / "data"

# Load real training logs
v1 = pd.read_csv(
    DATA / "v1_training_results.csv"
)

v2 = pd.read_csv(
    DATA / "v2_training_results.csv"
)

v1.columns = v1.columns.str.strip()
v2.columns = v2.columns.str.strip()

v1 = v1.sort_values("epoch")
v2 = v2.sort_values("epoch")

# Presentation theme
BACKGROUND = "#FCFAF4"
V1_COLOR = "#FFC099"
V2_COLOR = "#DB4A2B"
TEXT_COLOR = "#382D27"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "text.color": TEXT_COLOR,
    "axes.labelcolor": TEXT_COLOR,
    "xtick.color": TEXT_COLOR,
    "ytick.color": TEXT_COLOR
})

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

fig.patch.set_facecolor(BACKGROUND)

loss_metrics = [
    ("box_loss", "Bounding Box Loss"),
    ("cls_loss", "Classification Loss"),
    ("dfl_loss", "Distribution Focal Loss")
]

models = [
    ("V1", v1, V1_COLOR),
    ("V2", v2, V2_COLOR)
]

# Training and validation loss curves
for ax, (metric, title) in zip(
        axes.flat, loss_metrics):

    for name, df, color in models:

        ax.plot(
            df["epoch"],
            df[f"train/{metric}"],
            color=color,
            linewidth=2.5,
            linestyle="-"
        )

        ax.plot(
            df["epoch"],
            df[f"val/{metric}"],
            color=color,
            linewidth=2.5,
            linestyle="--"
        )

    ax.set_title(
        title,
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Epoch")
    ax.set_ylabel("Loss")

# Validation mAP progression
ax = axes[1, 1]

for name, df, color in models:

    ax.plot(
        df["epoch"],
        df["metrics/mAP50(B)"],
        color=color,
        linewidth=2.5,
        marker="o",
        markersize=3
    )

ax.set_title(
    "Validation mAP@50 Progression",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Epoch")
ax.set_ylabel("mAP@50")
ax.set_ylim(0, 1)
ax.yaxis.set_major_formatter(PercentFormatter(1))

# Common chart styling
for ax in axes.flat:

    ax.set_facecolor(BACKGROUND)

    ax.set_xticks([1, 5, 10, 15, 20, 25, 30])

    ax.grid(
        linestyle="--",
        alpha=0.25
    )

    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.spines["left"].set_color("#C8BDB3")
    ax.spines["bottom"].set_color("#C8BDB3")

# Dashboard title
fig.suptitle(
    "YOLO11n - Training & Validation Analysis",
    fontsize=24,
    fontweight="bold",
    y=0.97
)

# Common legend
legend_elements = [
    Line2D(
        [0], [0],
        color=V1_COLOR,
        lw=4,
        label="V1 - Initial Training"
    ),
    Line2D(
        [0], [0],
        color=V2_COLOR,
        lw=4,
        label="V2 - Fine-Tuning"
    ),
    Line2D(
        [0], [0],
        color=TEXT_COLOR,
        lw=2,
        linestyle="-",
        label="Training Loss"
    ),
    Line2D(
        [0], [0],
        color=TEXT_COLOR,
        lw=2,
        linestyle="--",
        label="Validation Loss"
    )
]

fig.legend(
    handles=legend_elements,
    loc="upper center",
    bbox_to_anchor=(0.5, 0.92),
    ncol=4,
    frameon=False,
    fontsize=11
)

# Methodology note
fig.text(
    0.5,
    0.025,
    "Source: Ultralytics results.csv | "
    "V1 and V2 use different validation datasets",
    ha="center",
    fontsize=10,
    color="#75665D"
)

plt.tight_layout(
    rect=[0, 0.06, 1, 0.86],
    h_pad=3,
    w_pad=3
)

# Save high-resolution dashboard
output = FIGURES / "02_training_analysis.png"

plt.savefig(
    output,
    dpi=300,
    bbox_inches="tight",
    facecolor=BACKGROUND
)

# Export combined training history
history = pd.concat([
    v1.assign(Model="V1"),
    v2.assign(Model="V2")
], ignore_index=True)

history.to_csv(
    REPORTS / "training_history.csv",
    index=False
)

# Print training summary
print("\nTRAINING SUMMARY")

for name, df, color in models:

    print(f"\n{name}")
    print(f"Completed epochs: {df['epoch'].max()}")
    print(f"Training hours: {df['time'].iloc[-1] / 3600:.2f}")
    print(f"Final mAP@50: {df['metrics/mAP50(B)'].iloc[-1]:.4f}")

print(f"\nChart saved to: {output}")

plt.show()
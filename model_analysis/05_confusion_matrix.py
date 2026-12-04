
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import PercentFormatter


# ==================================================
# 1. OUTPUT DIRECTORY
# ==================================================

BASE_DIR = Path(__file__).resolve().parent
FIGURES_DIR = BASE_DIR / "figures"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)


# ==================================================
# 2. CLASS NAMES
# ==================================================

classes = [
    "Apple",
    "Banana",
    "Tomato",
    "Potato",
    "Carrot",
    "Broccoli",
    "Egg",
    "Milk",
    "Cheese",
    "Background"
]


# ==================================================
# 3. ORIGINAL CONFUSION MATRICES
# Rows: Predicted classes
# Columns: True classes
# ==================================================

v1 = np.array([
    [3, 0, 1, 1, 1, 0, 0, 5, 0, 374],
    [0, 4, 0, 0, 0, 0, 1, 0, 0, 534],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 298],
    [0, 5, 0, 925, 4, 0, 0, 2, 14, 6824],
    [0, 0, 0, 0, 3, 0, 0, 0, 0, 798],
    [0, 4, 0, 0, 2, 44, 0, 1, 2, 1869],
    [1, 0, 1, 0, 0, 0, 3, 1, 0, 1273],
    [0, 1, 0, 0, 0, 0, 1, 8, 2, 1091],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, 1430],
    [0, 9, 2, 10, 8, 0, 0, 3, 1, 0]
])

v2 = np.array([
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 155],
    [0, 15, 0, 0, 0, 0, 0, 0, 3, 1307],
    [1, 0, 0, 1, 0, 0, 0, 0, 0, 207],
    [0, 0, 0, 921, 0, 0, 0, 0, 0, 4732],
    [0, 3, 0, 1, 17, 0, 0, 0, 1, 2434],
    [0, 0, 0, 5, 0, 44, 0, 0, 0, 1010],
    [1, 0, 1, 0, 0, 0, 3, 0, 0, 836],
    [0, 1, 0, 0, 0, 0, 2, 14, 3, 891],
    [0, 1, 0, 0, 0, 0, 0, 4, 13, 1638],
    [0, 3, 3, 9, 1, 0, 0, 2, 0, 0]
])


# ==================================================
# 4. COLUMN NORMALIZATION
# ==================================================

def normalize_matrix(matrix):

    column_sums = matrix.sum(axis=0, keepdims=True)

    return np.divide(
        matrix,
        column_sums,
        out=np.zeros_like(matrix, dtype=float),
        where=column_sums != 0
    )


v1_normalized = normalize_matrix(v1)
v2_normalized = normalize_matrix(v2)


def create_annotations(matrix):

    annotations = np.empty(matrix.shape, dtype=object)

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):

            if matrix[i, j] == 0:
                annotations[i, j] = ""
            else:
                annotations[i, j] = f"{matrix[i, j]:.1%}"

    return annotations


# ==================================================
# 5. DESIGN SETTINGS
# ==================================================

BACKGROUND = "#FCFAF4"
TEXT_COLOR = "#352E29"
ORANGE = "#DB4A2B"
MUTED = "#756B63"

cmap = LinearSegmentedColormap.from_list(
    "fridgemind",
    [
        "#FCFAF4",
        "#FBE3DC",
        "#FFC099",
        "#F28C62",
        "#DB4A2B",
        "#96351F"
    ]
)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "text.color": TEXT_COLOR,
    "axes.labelcolor": TEXT_COLOR,
    "xtick.color": TEXT_COLOR,
    "ytick.color": TEXT_COLOR,
    "figure.facecolor": BACKGROUND,
    "axes.facecolor": BACKGROUND
})


# ==================================================
# 6. INDIVIDUAL CONFUSION MATRIX VISUALIZATION
# ==================================================

def plot_confusion_matrix(matrix, title, filename):

    fig, ax = plt.subplots(
        figsize=(12, 12),
        facecolor=BACKGROUND
    )

    # Layout and spacing

    fig.subplots_adjust(
        left=0.18,
        right=0.92,
        top=0.84,
        bottom=0.19
    )

    # Heatmap

    heatmap = sns.heatmap(
        matrix,
        ax=ax,
        cmap=cmap,
        vmin=0,
        vmax=1,
        annot=create_annotations(matrix),
        fmt="",
        annot_kws={
            "fontsize": 8
        },
        xticklabels=classes,
        yticklabels=classes,
        linewidths=0.8,
        linecolor=BACKGROUND,
        square=True,
        cbar=True,
        cbar_kws={
            "shrink": 0.80,
            "pad": 0.04
        }
    )

    # Model title
    # No subtitle to prevent overlapping

    fig.suptitle(
        title,
        fontsize=22,
        fontweight="bold",
        color=TEXT_COLOR,
        y=0.94
    )

    # Axis labels

    ax.set_xlabel(
        "True Class",
        fontsize=13,
        labelpad=14
    )

    ax.set_ylabel(
        "Predicted Class",
        fontsize=13,
        labelpad=14
    )

    ax.tick_params(
        axis="both",
        length=0,
        labelsize=10
    )

    # X-axis class names

    plt.setp(
        ax.get_xticklabels(),
        rotation=45,
        ha="right",
        rotation_mode="anchor"
    )

    # Y-axis class names

    plt.setp(
        ax.get_yticklabels(),
        rotation=0
    )

    # Annotation contrast

    for text in ax.texts:

        row = int(text.get_position()[1])
        col = int(text.get_position()[0])

        if matrix[row, col] >= 0.65:
            text.set_color("white")
        else:
            text.set_color(TEXT_COLOR)

    # Colorbar

    colorbar = heatmap.collections[0].colorbar

    colorbar.set_ticks(
        np.linspace(0, 1, 6)
    )

    colorbar.ax.yaxis.set_major_formatter(
        PercentFormatter(xmax=1)
    )

    colorbar.ax.tick_params(
        labelsize=10
    )

    colorbar.outline.set_visible(False)

    # Save individual figure

    output_path = FIGURES_DIR / filename

    fig.savefig(
        output_path,
        dpi=300,
        facecolor=BACKGROUND
    )

    print(f"Chart saved to: {output_path}")

    return fig


# ==================================================
# 7. GENERATE V1 AND V2 FIGURES
# ==================================================

plot_confusion_matrix(
    v1_normalized,
    "V1 - Initial Model",
    "05_confusion_matrix_v1.png"
)

plot_confusion_matrix(
    v2_normalized,
    "V2 - Fine-Tuned Model",
    "06_confusion_matrix_v2.png"
)

print("\nBoth confusion matrices saved successfully.")

plt.show()

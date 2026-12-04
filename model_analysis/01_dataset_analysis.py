from pathlib import Path
from collections import Counter
import pandas as pd
import yaml

# Project and analysis paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

ANALYSIS_ROOT = Path(__file__).resolve().parent
REPORTS_DIR = ANALYSIS_ROOT / "reports"

# Dataset paths
DATASETS = {
    "V1": PROJECT_ROOT / "datasets" / "fridgemind_combined",
    "V2": PROJECT_ROOT / "datasets" / "fridgemind_improved"
}

SPLITS = ["train", "valid", "test"]

IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".webp", ".bmp"
}


# Read class names from YAML
def load_class_names(dataset_path):

    with open(dataset_path / "data.yaml",
              "r", encoding="utf-8") as file:

        config = yaml.safe_load(file)

    names = config["names"]

    if isinstance(names, list):
        return dict(enumerate(names))

    return {int(key): value for key, value in names.items()}


# Count images and annotated objects
def analyze_split(dataset_path, split, class_names):

    images_dir = dataset_path / split / "images"
    labels_dir = dataset_path / split / "labels"

    if not images_dir.is_dir() or not labels_dir.is_dir():
        raise FileNotFoundError(
            f"Missing dataset directory: {dataset_path / split}"
        )

    images = [
        file for file in images_dir.rglob("*")
        if file.is_file()
        and file.suffix.lower() in IMAGE_EXTENSIONS
    ]

    label_files = list(labels_dir.rglob("*.txt"))

    class_counts = Counter()

    for label_file in label_files:

        with open(label_file, "r", encoding="utf-8") as file:

            for line in file:

                parts = line.strip().split()

                if not parts:
                    continue

                class_id = int(parts[0])

                if class_id not in class_names:
                    raise ValueError(
                        f"Unknown class ID in {label_file}"
                    )

                class_counts[class_id] += 1

    return len(images), len(label_files), class_counts


# Analyze both dataset versions
def main():

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    summary_rows = []
    class_rows = []

    for version, dataset_path in DATASETS.items():

        class_names = load_class_names(dataset_path)

        for split in SPLITS:

            image_count, label_count, counts = analyze_split(
                dataset_path,
                split,
                class_names
            )

            summary_rows.append({
                "Model": version,
                "Split": split,
                "Images": image_count,
                "Label Files": label_count,
                "Objects": sum(counts.values())
            })

            for class_id, class_name in class_names.items():

                class_rows.append({
                    "Model": version,
                    "Split": split,
                    "Class": class_name,
                    "Object Count": counts[class_id]
                })

    # Create DataFrames
    summary_df = pd.DataFrame(summary_rows)
    class_df = pd.DataFrame(class_rows)

    # Dataset overview
    print("\n" + "=" * 65)
    print("FRIDGEMIND - DATASET OVERVIEW")
    print("=" * 65)

    print(summary_df.to_string(index=False))

    # Training class distribution
    train_df = class_df[class_df["Split"] == "train"]

    comparison = train_df.pivot(
        index="Class",
        columns="Model",
        values="Object Count"
    )

    comparison["Difference"] = (
        comparison["V2"] - comparison["V1"]
    )

    print("\n" + "=" * 65)
    print("TRAINING DATASET - CLASS DISTRIBUTION")
    print("=" * 65)

    print(comparison.to_string())

    # Class imbalance analysis
    print("\n" + "=" * 65)
    print("CLASS IMBALANCE ANALYSIS")
    print("=" * 65)

    for version in DATASETS:

        counts = comparison[version]

        largest = counts.max()
        smallest = counts.min()

        print(f"\n{version}")
        print(f"Majority class: {counts.idxmax()} ({largest})")
        print(f"Minority class: {counts.idxmin()} ({smallest})")

        if smallest > 0:
            ratio = largest / smallest
            print(f"Imbalance ratio: {ratio:.2f}:1")
        else:
            print("Imbalance ratio: undefined (empty class)")

    # Export analysis reports
    summary_df.to_csv(
        REPORTS_DIR / "dataset_summary.csv",
        index=False
    )

    class_df.to_csv(
        REPORTS_DIR / "class_distribution.csv",
        index=False
    )

    comparison.to_csv(
        REPORTS_DIR / "training_class_comparison.csv"
    )

    print("\nAnalysis completed successfully.")
    print(f"Reports saved to: {REPORTS_DIR}")


if __name__ == "__main__":
    main()

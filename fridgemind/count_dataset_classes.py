
from pathlib import Path
from collections import Counter
import yaml

# Veri setinin konumu
dataset_dir = (
    Path(__file__).resolve().parent.parent
    / "datasets"
    / "Fridge Items.v2i.yolov11"
)

# Orijinal sınıf listesini oku
yaml_path = dataset_dir / "data_original.yaml"

with open(yaml_path, "r", encoding="utf-8") as file:
    data = yaml.safe_load(file)

names = data["names"]

# Hedef 9 ürün ve veri setindeki olası isimleri
target_aliases = {
    "apple": ["apple"],
    "banana": ["banana"],
    "tomato": ["tomato", "tomatoe"],
    "potato": ["potato", "potatoe"],
    "carrot": ["carrot"],
    "broccoli": ["broccoli", "brocoli"],
    "egg": ["egg", "eggs"],
    "milk": ["milk"],
    "cheese": ["cheese"],
}

# Her sınıfın kaç kez etiketlendiğini say
counts = Counter()
file_stats = Counter()

for split in ["train", "valid", "test"]:
    labels_dir = dataset_dir / split / "labels"

    if not labels_dir.exists():
        print(f"Uyarı: {labels_dir} bulunamadı.")
        continue

    for label_file in labels_dir.glob("*.txt"):
        classes_in_file = set()

        for line in label_file.read_text(encoding="utf-8").splitlines():
            parts = line.split()

            if not parts:
                continue

            class_id = int(parts[0])
            counts[class_id] += 1
            classes_in_file.add(class_id)

        if not classes_in_file:
            file_stats["boş etiket dosyası"] += 1
        else:
            has_target = any(
                names[class_id].lower() in
                [alias for aliases in target_aliases.values() for alias in aliases]
                for class_id in classes_in_file
            )

            has_other = any(
                names[class_id].lower() not in
                [alias for aliases in target_aliases.values() for alias in aliases]
                for class_id in classes_in_file
            )

            if has_target and has_other:
                file_stats["hedef ve diğer sınıflar birlikte"] += 1
            elif has_target:
                file_stats["yalnızca hedef sınıflar"] += 1
            else:
                file_stats["hedef dışı sınıflar"] += 1

print("\n--- HEDEF 9 SINIFIN ETİKET SAYILARI ---")

for target, aliases in target_aliases.items():
    total = 0
    print(f"\n{target.upper()}:")

    for class_id, name in enumerate(names):
        if name.lower() in aliases:
            amount = counts[class_id]
            total += amount
            print(f"  ID {class_id} - {name}: {amount}")

    print(f"  TOPLAM: {total}")

print("\n--- DOSYA İSTATİSTİKLERİ ---")
for description, amount in file_stats.items():
    print(f"{description}: {amount}")

print("\n--- SPLIT BAZINDA HEDEF SINIF SAYILARI ---")

for split in ["train", "valid", "test"]:
    print(f"\n{split.upper()}")

    split_counts = Counter()
    labels_dir = dataset_dir / split / "labels"

    for label_file in labels_dir.glob("*.txt"):
        for line in label_file.read_text(encoding="utf-8").splitlines():
            parts = line.split()

            if not parts:
                continue

            class_id = int(parts[0])
            class_name = names[class_id].lower()

            for target, aliases in target_aliases.items():
                if class_name in aliases:
                    split_counts[target] += 1

    for target in target_aliases:
        print(f"{target}: {split_counts[target]}")

print("\nSayım tamamlandı.")

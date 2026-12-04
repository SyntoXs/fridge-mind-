from pathlib import Path


def main():
    from ultralytics import YOLO

    project_root = Path(__file__).resolve().parents[1]

    model = YOLO(str(project_root / "yolo11n.pt"))

    results = model.predict(
        source=str(project_root / "test_images/fridge_test.png"),
        save=True,
        conf=0.25
    )

    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            name = model.names[class_id]
            confidence = float(box.conf[0])

            print(f"Detected: {name} | Confidence: {confidence:.2f}")


if __name__ == "__main__":
    main()
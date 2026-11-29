from    ultralytics import YOLO
model=YOLO("yolo11n.pt")

results=model.predict(
    source="test_images/fridge_test.png",
    save=True,
    conf=0.25
)

for result in results:
    for box in result.boxes:
        class_id=int(box.cls[0])
        name=model.names[class_id]
        confidence=float(box.conf[0])

        print(f"Detected: {name} | Confidence: {confidence:.2f}")
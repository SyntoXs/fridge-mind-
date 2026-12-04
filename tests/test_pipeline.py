from pathlib import Path


def main():
    from fridgemind.image_recognition import detect_ingredients

    project_root = Path(__file__).resolve().parents[1]
    image_path = project_root / "test_images" / "fridge_test.png"

    # Fotoğraftaki malzemeleri tespit et
    ingredients = detect_ingredients(str(image_path))

    # Sonuçları yazdır
    print("\nGruplanmış malzemeler:")

    for item in ingredients:
        print(item)


if __name__ == "__main__":
    main()
from fridgemind.image_recognition import detect_ingredients
from fridgemind.ingredient_filter import filter_ingredients
from fridgemind.ingredient_counter import group_ingredients

# 1. Fotoğraftaki nesneleri tespit et
detected_objects = detect_ingredients("test_images/fridge_test.png")

# 2. Malzemeleri diğer nesnelerden ayır
filtered_results = filter_ingredients(detected_objects)

# 3. Malzemeleri isimlerine göre grupla ve adetlerini hesapla
grouped_ingredients = group_ingredients(filtered_results["ingredients"])

# 4. Sonuçları yazdır
print("\nGruplanmış malzemeler:")

for item in grouped_ingredients:
    print(item)

print("\nDesteklenmeyen tespitler:")

for item in filtered_results["unsupported"]:
    print(item)
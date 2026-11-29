"""
Test fixture alanı — Kişi 1/2/3'ün modülleri bu branch'te bulunmadığından
UI testleri sözleşmeye uyan sahte modüllerle çalışır.

install() sahte modülleri fridgemind.* adlarıyla sys.modules'e kaydeder.
Gerçek modüller merge sonrası fridgemind/ altında olduğunda bu alan
kullanılmaz ve app.py doğrudan gerçek modülleri import eder.
"""

import sys

from . import image_recognition, inventory, models, recipe_engine

FAKES = {
    "fridgemind.models": models,
    "fridgemind.inventory": inventory,
    "fridgemind.recipe_engine": recipe_engine,
    "fridgemind.image_recognition": image_recognition,
}


def install(include_image: bool = True) -> None:
    import fridgemind  # noqa: F401  (paket önce yüklenmeli)

    for name, module in FAKES.items():
        if name == "fridgemind.image_recognition" and not include_image:
            sys.modules.pop(name, None)
            continue
        sys.modules[name] = module


def uninstall() -> None:
    for name in FAKES:
        sys.modules.pop(name, None)
    # preferences ve history, sahte models'in ValidationError'ına bağlanmış olabilir;
    # sonraki testler gerçek modülle yeniden yüklesin.
    import fridgemind
    for name in ("history", "preferences"):
        sys.modules.pop(f"fridgemind.{name}", None)
        if hasattr(fridgemind, name):
            delattr(fridgemind, name)


def reset() -> None:
    inventory.reset()
    image_recognition.reset()

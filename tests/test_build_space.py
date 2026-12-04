"""Hugging Face Space klasörünü hazırlayan betiğin testleri (4. kişi)."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("build_space", ROOT / "scripts" / "build_space.py")
build_space = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_space)


@pytest.fixture(scope="module")
def space(tmp_path_factory):
    out = tmp_path_factory.mktemp("space") / "hf_space"
    files = build_space.build(out)
    return out, files


def test_uygulamanin_calismasi_icin_gerekenler_var(space):
    out, _ = space
    for rel in ["app.py", "fridgemind/weights/fridgemind_best.pt", "data/recipes.json", "database/schema.sql",
                ".streamlit/config.toml", "assets/logo.svg", "static/fonts/Fraunces-latin.woff2",
                "demo/buzdolabi_ornek.jpg", "demo/ornek_fis.png",
                "Dockerfile", "README.md", "requirements.txt", "start.sh"]:
        assert (out / rel).is_file(), rel
    assert (out / "data").is_dir()


def test_gercek_veri_veri_seti_ve_testler_gitmez(space):
    out, files = space
    assert not (out / "data" / "fridgemind.db").exists()
    assert not (out / "data" / "demo.db").exists()
    for rel in files:
        assert not rel.startswith(("datasets/", "runs/", "tests/", "test_images/", "docs/")), rel
        assert "__pycache__" not in rel
    assert not (out / "fridgemind" / "benchmark.py").exists()


def test_app_importlari_pakette(space):
    out, _ = space
    for module in ["analytics", "demo_data", "history", "image_recognition", "inventory", "preferences",
                   "receipt_reader", "recipe_engine", "translations", "database", "models", "config"]:
        assert (out / "fridgemind" / f"{module}.py").is_file(), module


def test_paket_kucuk(space):
    out, files = space
    size = sum((out / f).stat().st_size for f in files)
    assert size < 20_000_000


def test_space_ayarlari():
    readme = (ROOT / "deploy" / "huggingface" / "README.md").read_text(encoding="utf-8")
    assert "sdk: docker" in readme and "app_port: 7860" in readme
    start = (ROOT / "deploy" / "huggingface" / "start.sh").read_text(encoding="utf-8")
    assert "build_demo_database" in start and "FRIDGEMIND_DB" in start
    assert "--server.port 7860" in start and "--server.enableXsrfProtection false" in start
    docker = (ROOT / "deploy" / "huggingface" / "Dockerfile").read_text(encoding="utf-8")
    assert "download.pytorch.org/whl/cpu" in docker and "useradd -m -u 1000 user" in docker


def test_space_paket_surumleri_projeyle_ayni():
    def pins(path):
        out = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.split("#")[0].strip()
            if "==" in line:
                name, ver = line.split("==")
                out[name.strip().lower()] = ver.strip()
        return out
    project = pins(ROOT / "requirements.txt")
    space_pins = pins(ROOT / "deploy" / "huggingface" / "requirements.txt")
    for name, ver in space_pins.items():
        assert project.get(name) == ver, name
    docker = (ROOT / "deploy" / "huggingface" / "Dockerfile").read_text(encoding="utf-8")
    assert f"torch=={project['torch']}" in docker


def test_proje_klasoru_cikti_olamaz():
    with pytest.raises(ValueError):
        build_space.build(ROOT)


@pytest.mark.parametrize("rel", ["data", "fridgemind", "build/../data"])
def test_proje_icinde_build_disi_cikti_olamaz(rel):
    target = ROOT / rel
    before = sorted(p.name for p in target.resolve().iterdir())
    with pytest.raises(ValueError):
        build_space.build(target)
    assert sorted(p.name for p in target.resolve().iterdir()) == before

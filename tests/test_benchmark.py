from fridgemind.benchmark import (
    find_missing_loop,
    make_dataset,
    match_all_loop,
    match_all_set,
    timed,
)
from fridgemind.recipe_engine import find_missing_ingredients


def test_loop_and_set_versions_give_same_result():
    recipes, available = make_dataset(200, 10)
    assert match_all_loop(recipes, available) == match_all_set(recipes, available)


def test_loop_version_handles_edge_cases():
    assert find_missing_loop([], ["egg"]) == []
    assert find_missing_loop(["egg"], []) == ["egg"]
    assert find_missing_loop(["a", "b"], ["b"]) == find_missing_ingredients(["a", "b"], ["b"])


def test_timed_decorator_records_duration_and_keeps_result():
    @timed
    def add(a, b):
        return a + b

    assert add(1, 2) == 3
    assert add.last_duration is not None and add.last_duration >= 0
    assert add.__name__ == "add"


def test_dataset_is_reproducible():
    assert make_dataset(20, 10) == make_dataset(20, 10)

import os
from pathlib import Path


RECIPE = (
    "Brown 2 tbsp salted butter over medium heat; add 250g cooked gnocchi and 6 sage leaves. Fry 3 min, turning, for crisp edges and nutty sage butter."
)


def main():
    assert 1 <= len(RECIPE) <= 160
    assert "\n" not in RECIPE and "\r" not in RECIPE
    assert "http" not in RECIPE.lower() and "www" not in RECIPE.lower()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

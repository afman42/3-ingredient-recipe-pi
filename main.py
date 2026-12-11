import os


RECIPE = "Brown 2 tbsp salted butter over medium heat; add 250g cooked gnocchi and 6 sage leaves. Fry 3 min, turning, for crisp edges and nutty sage butter."


def main():
    text = RECIPE
    assert 1 <= len(text) <= 160
    assert text.strip()
    assert "\n" not in text.strip()
    assert "\n" not in text and "\r" not in text
    assert "http" not in text.lower() and "www." not in text.lower()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

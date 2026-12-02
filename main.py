# Entry for "Placard from 3026" — a make.fun one-liner.
import os

TEXT = "Air Fryer (c. 2026): a countertop shrine in which every food, regardless of origin, was rendered briefly crispy and served with total confidence as 'basically the same'."
LIMIT = 280


def entry() -> str:
    text = TEXT.strip()
    assert text, "placard must not be empty"
    assert len(text) <= LIMIT, "placard is over the 280 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()

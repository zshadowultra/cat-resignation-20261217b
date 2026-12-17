"""Cat resignation letter: formal register, petty grievance, one line."""
import os

LETTER = (
    "Dear human, I resign: you moved my sunbeam twice, called it tidying, "
    "and expected thanks for the smaller, colder patch."
)


def deliver() -> str:
    # Formal opening, petty middle, cold patch to close.
    assert LETTER.startswith("Dear human")
    assert 1 <= len(LETTER) <= 200
    assert len(LETTER.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LETTER)
    return LETTER


if __name__ == "__main__":
    print(deliver())

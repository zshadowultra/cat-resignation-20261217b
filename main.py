"""Entry for make.fun bounty u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28."""
import os

ENTRY = "Dear human, I resign: you moved my sunbeam twice, called it 'tidying,' and expected gratitude for the smaller, colder patch."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

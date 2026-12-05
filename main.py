"""Write the apology entry. Python 3.13 stdlib only."""

from pathlib import Path

ENTRY = "Sorry — I pinged grok-4.7 forty times on xhigh for one answer. The bill replied first."


def main() -> None:
    text = ENTRY.strip()
    assert text and not text.isspace()
    assert 1 <= len(text) <= 200, len(text)
    Path("/output/entry.txt").write_text(text + "\n", encoding="utf-8")
    print(len(text))
    print(text)


if __name__ == "__main__":
    main()

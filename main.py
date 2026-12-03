import os

WORD = "defenestration"

OUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    with open(OUT, "r", encoding="utf-8") as check:
        if check.read() != WORD:
            raise SystemExit("entry mismatch")
    print(WORD)


if __name__ == "__main__":
    main()

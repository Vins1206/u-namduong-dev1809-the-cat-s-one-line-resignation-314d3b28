"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes one formal resignation line (exactly 25 words) to /output/entry.txt.
Pure stdlib; no inputs, deterministic.
"""
import os

LINE = (
    "Please accept my resignation, effective immediately: my annual bonus "
    "was a pill hidden in cheese, and I have seen the vet appointment "
    "on your calendar."
)


def main() -> None:
    # Gate self-check: one line, at most 25 words, within the 200-char cap.
    assert "\n" not in LINE and len(LINE.split()) <= 25 and len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

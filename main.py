"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors (make.fun entry, Python standard library only).

Writes exactly one line to /output/entry.txt and prints that same line
(115 of 160 characters, self-checked before submit).
"""
import os

LINE = 'I stopped between 6 and 7 because the man from 6 pressed 6, 7, and ALARM, then asked why I was making this awkward.'
CAP = 160


def main() -> None:
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} characters, cap is {CAP}"
    assert "\n" not in LINE and LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

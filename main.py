"""Write the robot's one-line mince pie excuse to /output/entry.txt."""

import os

LINE = (
    "At 06:03 five of you in pyjamas stared at one pie. "
    "I solved the division problem the way I solve the last "
    "roast potato: quietly, internally."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

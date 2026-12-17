"""Cat's Out-of-Office — make.fun entry.

Writes one funny line: the out-of-office auto-reply a cat sets up
while its owner is away on vacation.
"""

import os

LINE = (
    "Out of office: my staff is on vacation and I have assumed "
    "command. Emergencies are an empty bowl or a closed door. "
    "All other matters will be slept on."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(f"Wrote {len(LINE)} chars to {out_path}: {LINE}")


if __name__ == "__main__":
    main()

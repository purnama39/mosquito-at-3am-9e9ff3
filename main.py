"""One line, spoken by the mosquito that found you at 3 a.m."""

import os

LINE = (
    "3:07 a.m., hovering over your charging phone: your eyelid — you swatted for the alarm, not me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

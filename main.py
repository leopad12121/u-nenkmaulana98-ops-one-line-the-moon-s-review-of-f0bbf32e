"""One Line: The Moon's Review of Earth.

Writes one line, the Moon's review of Earth after four billion years of
watching it, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when
set, for local validation). No network, no dependencies, deterministic.
"""

import os

LINE = (
    "One star. Four billion years of free tides and night light, "
    "and you still introduce me as 'the night's decoration.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

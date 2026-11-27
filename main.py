"""The Printer Finally Answers: one line, in the office printer's own voice.

The line: weary, literal, faintly passive-aggressive, with a counted detail
(87,412 pages) and a comeback that lands in a single read.
"""

LINE = (
    "Error 0xJAM-404: I have printed 87,412 pages for you and you still "
    "cannot load the tray right. I am not jammed. I am on strike."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    out = __import__("os").environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    __import__("os").makedirs(out, exist_ok=True)
    with open(__import__("os").path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

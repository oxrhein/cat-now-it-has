"""Cat excuse for knocking it over — one line, written to the output folder."""

import os

LINE = (
    "I knocked it over because it was the only thing here that "
    "hadn't learned to move when I stare. Now it has."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE and 1 <= len(written) <= 280
    assert "\n" not in written.strip()
    print(f"entry ready: wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()

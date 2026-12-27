import os
from pathlib import Path

LINE = (
    "You rehearsed quitting to my steam wand at 11:47 p.m., so I'm "
    "drip-feeding Monday until you delete the resignation: blackmail."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

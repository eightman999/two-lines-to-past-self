import os
from pathlib import Path

TEXT = (
    "Do not press deploy at 6 p.m. on the Friday before the long weekend, "
    "no matter how green the dashboard looks.\n"
    "That one click turned a quiet weekend into a war room, and taught me "
    "that green lights lie most politely right before holidays."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

import os
from pathlib import Path

TEXT = (
    "When the senior engineer goes quiet in the review, do not fill the silence "
    "by approving your own pull request.\n"
    "His pause was the last free warning I ever got; everything after it arrived "
    "as an invoice in production incidents."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

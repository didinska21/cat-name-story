"""Write the selected cat-name story as deterministic UTF-8 text with one newline."""

import argparse
from pathlib import Path


ENTRY = "Mrs Chippy — he followed the ship's carpenter everywhere; the 'Mrs' was a mistake."


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("/output"),
        help="Directory for entry.txt (default: /output).",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

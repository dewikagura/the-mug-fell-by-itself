"""The mug fell by itself.

A house cat sits calmly beside a toppled coffee mug and its spill,
wearing an expression of complete innocence. This program simply places
the prepared artwork at the scored output path: it locates entry.jpg
next to this program file, makes sure the output directory exists,
and writes the asset bytes unchanged to /output/entry.png.
"""

from pathlib import Path

ASSET_NAME = "entry.jpg"
OUTPUT_PATH = Path("/output/entry.png")


def main() -> None:
    asset_path = Path(__file__).resolve().parent / ASSET_NAME
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(asset_path.read_bytes())


if __name__ == "__main__":
    main()

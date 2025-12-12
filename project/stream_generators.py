import argparse
from pathlib import Path

from capymoa.stream import (
    LEDGeneratorDrift,
    RandomRBFGeneratorDrift,
    WaveformGeneratorDrift,
)

from . import arg


def main(
        *,
        output_dir: Path,
):
    """Main function for stream generators module."""
    print(f"Output directory is set to: {output_dir}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Stream Generators Module")
    parser.add_argument(
        "--output-dir",
        type=arg.dir,
        required=True
    )
    args = parser.parse_args()
    main(
        output_dir=args.output_dir)

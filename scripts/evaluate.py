"""Evaluate task entry point; implementation required."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Evaluate the project.")
    parser.add_argument("--config", type=Path, default=Path("configs/default.toml"))
    parser.parse_args()
    parser.exit(2, "Not implemented: add task logic to src/projectai/training/ and call it here.\n")


if __name__ == "__main__":
    main()

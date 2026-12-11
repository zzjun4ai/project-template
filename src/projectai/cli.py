"""Command-line entry point."""

import argparse
from importlib.metadata import version


def main(argv=None):
    parser = argparse.ArgumentParser(description="ProjectAI command-line tools.")
    parser.add_argument("--version", action="version", version=version("projectai"))
    parser.parse_args(argv)
    parser.print_help()


if __name__ == "__main__":
    main()

"""Convert temperatures from Celsius to Fahrenheit."""

import argparse


def celsius_to_fahrenheit(celsius: float) -> float:
    """Return the equivalent temperature in degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


def main() -> None:
    """Convert the Celsius value supplied on the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("celsius", type=float)
    args = parser.parse_args()
    print(f"{celsius_to_fahrenheit(args.celsius):g} °F")


if __name__ == "__main__":
    main()

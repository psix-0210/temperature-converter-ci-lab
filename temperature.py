"""Convert temperatures between Celsius and Fahrenheit."""

import argparse


def celsius_to_fahrenheit(celsius: float) -> float:
    """Return the equivalent temperature in degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius. For example, 77 F converts to 25 C."""
    return (fahrenheit - 32) * 5 / 9


def main() -> None:
    """Convert the temperature value supplied on the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("temperature", type=float)
    parser.add_argument("--reverse", action="store_true", help="convert °F to °C")
    args = parser.parse_args()
    if args.reverse:
        print(f"{fahrenheit_to_celsius(args.temperature):g} °C")
    else:
        print(f"{celsius_to_fahrenheit(args.temperature):g} °F")


if __name__ == "__main__":
    main()

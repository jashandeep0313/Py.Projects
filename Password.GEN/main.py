import sys
import argparse

sys.dont_write_bytecode = True

from generator import generate_password
from strength_checker import evaluate_strength
from utils import validate_length


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Secure password generator with strength evaluation."
    )
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=None,
        help="Password length (minimum 4). If omitted, prompts interactively.",
    )
    parser.add_argument(
        "-n",
        "--number",
        type=int,
        default=1,
        help="Number of passwords to generate.",
    )
    parser.add_argument(
        "-s",
        "--show-strength",
        action="store_true",
        help="Show strength evaluation for each generated password.",
    )
    return parser


def prompt_length() -> int:
    while True:
        try:
            raw_value = input("Enter password length (minimum 4): ").strip()
            length = int(raw_value)
            return validate_length(length)
        except ValueError:
            print("Invalid input. Please enter an integer greater than or equal to 4.")
        except (KeyboardInterrupt, EOFError):
            print("\nInput cancelled.")
            raise


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    length = args.length if args.length is not None else prompt_length()

    for index in range(args.number):
        password = generate_password(length)
        print(f"Password {index + 1}: {password}")

        if args.show_strength:
            score, category = evaluate_strength(password)
            print(f"Strength: {category} ({score}/100)")


if __name__ == "__main__":
    main()

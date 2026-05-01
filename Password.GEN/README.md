# Password Generator

A simple secure password generator with strength evaluation.

## Files

- `main.py`: Command-line interface for generating passwords.
- `generator.py`: Generates secure random passwords using `secrets`.
- `strength_checker.py`: Evaluates password strength and returns a score.
- `utils.py`: Shared helper utilities.
- `requirements.txt`: Python requirements for the package.

## Requirements

- Python 3.8 or newer

## Usage

From the `password_generator` folder:

```bash
python main.py --length 16 --number 3 --show-strength
```

## Features

- Secure random passwords using the Python standard library
- Includes lowercase, uppercase, digits, and symbols
- Optional password strength scoring

## Notes

This package uses only standard library modules, so no additional dependencies are required.

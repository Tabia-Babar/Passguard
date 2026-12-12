"""PassGuard: scores a password and explains how to make it stronger."""
import getpass
import os

COMMON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "common.txt")
COLORS = {"Weak": "\033[91m", "Medium": "\033[93m", "Strong": "\033[92m"}
RESET = "\033[0m"


def check_length(pw):
    """0 points under 8 characters, 1 for 8-11, 2 for 12 or more."""
    if len(pw) >= 12:
        return 2
    if len(pw) >= 8:
        return 1
    return 0


def has_lower(pw):
    return any(c.islower() for c in pw)


def has_upper(pw):
    return any(c.isupper() for c in pw)


def has_digit(pw):
    return any(c.isdigit() for c in pw)


def has_symbol(pw):
    return any(not c.isalnum() and not c.isspace() for c in pw)


def load_common(path=COMMON_FILE):
    """Stretch goal: one common password per line. The file is optional."""
    try:
        with open(path, encoding="utf-8") as f:
            return {line.strip().lower() for line in f if line.strip()}
    except FileNotFoundError:
        return set()


def rate(pw, common=frozenset()):
    """Return (score out of 6, rating, list of tips)."""
    score = check_length(pw)
    tips = []

    if len(pw) < 12:
        tips.append("Use at least 12 characters.")

    rules = [
        (has_lower, "Add a lowercase letter."),
        (has_upper, "Add an uppercase letter."),
        (has_digit, "Add a number."),
        (has_symbol, "Add at least one symbol."),
    ]
    for check, tip in rules:
        if check(pw):
            score += 1
        else:
            tips.append(tip)

    if pw.lower() in common:
        tips.insert(0, "This is a very common password. Choose another.")
        return 0, "Weak", tips

    if len(pw) < 8 or score <= 3:
        rating = "Weak"
    elif score == 4:
        rating = "Medium"
    else:
        rating = "Strong"
    return score, rating, tips


def show_report(score, rating, tips):
    """Print a coloured strength bar followed by the tips."""
    bar = "#" * score + "-" * (6 - score)
    print(f"\nStrength: {COLORS[rating]}[{bar}] {rating}{RESET} ({score}/6)")
    if tips:
        print("How to improve:")
        for tip in tips:
            print(f"  - {tip}")
    else:
        print("All checks passed.")


def main():
    os.system("")  # enables colours in older Windows terminals
    print("=== PassGuard: Password Strength Checker ===")
    pw = getpass.getpass("Enter a password (hidden): ")
    if not pw:
        print("No password entered.")
        return
    show_report(*rate(pw, load_common()))


if __name__ == "__main__":
    main()

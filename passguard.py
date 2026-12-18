"""PassGuard: scores a password and explains how to make it stronger."""
import getpass
import math
import os
import re

COMMON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "common.txt")
COLORS = {"Weak": "\033[91m", "Medium": "\033[93m", "Strong": "\033[92m"}
RESET = "\033[0m"

# Week 2 settings
MIN_COMMON_WORD_LEN = 5            # shorter words cause too many false alarms
KEYBOARD_ROWS = [
    "qwertyuiop", "asdfghjkl", "zxcvbnm",
    "1234567890", "abcdefghijklmnopqrstuvwxyz",
]
SEQ_LEN = 4                        # 4 keys in a row count as a sequence
GUESSES_PER_SECOND = 10_000_000_000  # stretch goal: fast offline attacker


# ---------------------------------------------------------------- Week 1 checks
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
    """One common password per line. The file is optional."""
    try:
        with open(path, encoding="utf-8") as f:
            return {line.strip().lower() for line in f if line.strip()}
    except FileNotFoundError:
        return set()


# ---------------------------------------------------------------- Week 2 checks
def estimate_entropy(pw):
    """Estimated entropy in bits: length * log2(pool_size)."""
    pool = 0
    if has_lower(pw):
        pool += 26
    if has_upper(pw):
        pool += 26
    if has_digit(pw):
        pool += 10
    if any(not c.isalnum() for c in pw):
        pool += 32
    if pool == 0:
        return 0.0
    return round(len(pw) * math.log2(pool), 1)


def find_common_words(pw, common):
    """Common passwords/words hidden inside the password (case-insensitive)."""
    low = pw.lower()
    return sorted(w for w in common if len(w) >= MIN_COMMON_WORD_LEN and w in low)


def has_keyboard_sequence(pw):
    """True for runs like qwer, asdf, 1234, abcd (forwards or backwards)."""
    low = pw.lower()
    for row in KEYBOARD_ROWS:
        for line in (row, row[::-1]):
            for i in range(len(line) - SEQ_LEN + 1):
                if line[i:i + SEQ_LEN] in low:
                    return True
    return False


def has_repeats(pw):
    """True for 3 or more of the same character in a row (aaa, 111)."""
    return re.search(r"(.)\1{2,}", pw) is not None


def has_year(pw):
    """True if the password contains a year like 1985 or 2004."""
    return re.search(r"(?<!\d)(19|20)\d{2}(?!\d)", pw) is not None


def format_duration(seconds):
    """Turn seconds into plain English."""
    if seconds < 1:
        return "instantly"
    units = [("year", 31_557_600), ("day", 86_400), ("hour", 3_600),
             ("minute", 60), ("second", 1)]
    if seconds >= 31_557_600 * 1_000_000_000:
        return "billions of years or more"
    if seconds >= 31_557_600 * 1_000_000:
        return "millions of years"
    if seconds >= 31_557_600 * 1_000:
        return "thousands of years"
    for name, size in units:
        if seconds >= size:
            n = int(seconds // size)
            return f"about {n:,} {name}{'s' if n != 1 else ''}"
    return "instantly"


def time_to_guess(bits, guesses_per_second=GUESSES_PER_SECOND):
    """Average time to crack: half of 2**bits guesses."""
    seconds = (2 ** bits) / 2 / guesses_per_second
    return format_duration(seconds)


# ---------------------------------------------------------------- scoring
def find_patterns(pw, common=frozenset()):
    """Return list of (penalty, tip) for every weak pattern found."""
    found = []
    words = find_common_words(pw, common)
    if words:
        found.append((2, f"Contains a common word ('{words[0]}'). Avoid dictionary words."))
    if has_keyboard_sequence(pw):
        found.append((1, "Contains a keyboard sequence like qwerty or 1234."))
    if has_repeats(pw):
        found.append((1, "Contains repeated characters like aaa or 111."))
    if has_year(pw):
        found.append((1, "Contains a year (like 2004). Years are easy to guess."))
    return found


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

    # Week 2: patterns lower the score even if the password is long
    penalty = 0
    pattern_tips = []
    for p, tip in find_patterns(pw, common):
        penalty += p
        pattern_tips.append(tip)
    score = max(0, score - penalty)
    tips = pattern_tips + tips

    if len(pw) < 8 or score <= 3:
        rating = "Weak"
    elif score == 4:
        rating = "Medium"
    else:
        rating = "Strong"
    return score, rating, tips


def show_report(score, rating, tips, pw=""):
    """Print a coloured strength bar, entropy, crack time and the tips."""
    bar = "#" * score + "-" * (6 - score)
    print(f"\nStrength: {COLORS[rating]}[{bar}] {rating}{RESET} ({score}/6)")
    if pw:
        bits = estimate_entropy(pw)
        print(f"Estimated entropy: {bits} bits")
        print(f"Time to guess (at {GUESSES_PER_SECOND:,} guesses/sec): {time_to_guess(bits)}")
        print("(Entropy is an estimate; patterns can make a password weaker than it looks.)")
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
    score, rating, tips = rate(pw, load_common())
    show_report(score, rating, tips, pw)


if __name__ == "__main__":
    main()
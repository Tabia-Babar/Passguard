# PassGuard

A command-line password strength checker written in Python. It scores a password, rates it Weak, Medium or Strong, estimates its entropy, spots common patterns and explains how to improve it.

## Features
- Hidden password input using `getpass`
- Length and character variety checks
- Common password detection (exact match and words hidden inside the password)
- **Entropy estimate in bits** (`length * log2(pool_size)`)
- **Pattern detection:** keyboard sequences (`qwerty`, `1234`), repeated characters (`aaa`), and years (`2004`)
- **Time-to-guess** shown in plain English (stretch goal)
- Colour-coded strength bar with clear tips
- 18 unit tests
- No third-party packages needed to run the tool

## Usage
```
git clone https://github.com/Tabia-Babar/Passguard.git
cd Passguard
python passguard.py
```

## Example output
Input: `Password2024!`
```
Strength: [###---] Weak (3/6)
Estimated entropy: 85.2 bits
Time to guess (at 10,000,000,000 guesses/sec): millions of years
(Entropy is an estimate; patterns can make a password weaker than it looks.)
How to improve:
  - Contains a common word ('password'). Avoid dictionary words.
  - Contains a year (like 2004). Years are easy to guess.
```
The entropy looks high, but the password is built from a common word plus a year, so it is rated Weak.

## Tests
```
pip install pytest
pytest -v
```
The tests use `unittest`, so `python -m unittest -v` works too.

## Scoring
| Rule | Points |
|---|---|
| 8-11 characters | 1 |
| 12 or more characters | 2 |
| Lowercase, uppercase, digit, symbol | 1 each |

**Pattern penalties (Week 2):**

| Pattern found | Penalty |
|---|---|
| Common word inside the password (5+ letters, from `common.txt`) | -2 |
| Keyboard sequence (4+ keys in a row, forwards or backwards) | -1 |
| Repeated characters (3 or more in a row) | -1 |
| Year (1900-2099) | -1 |

**Weak:** under 8 characters, or 3 points and below. **Medium:** 4. **Strong:** 5-6.
A password found in `common.txt` exactly scores 0. Scores for passwords with no pattern are the same as in Week 1.

## Entropy
Entropy is estimated as `length * log2(pool_size)`, where the pool is 26 for lowercase, 26 for uppercase, 10 for digits and 32 for symbols. This is only an estimate: patterns such as dictionary words or years make a password much easier to guess than its entropy suggests. The time-to-guess assumes an attacker making 10 billion guesses per second.

## Files
| File | Purpose |
|---|---|
| `passguard.py` | The checker |
| `common.txt` | Common passwords, one per line |
| `test_passguard.py` | Unit tests |

## Legal and ethical note
Scanning or attacking systems you do not own or have written permission to test is illegal. This project only runs on your own machine. The password is never printed or saved. Use sample passwords only.
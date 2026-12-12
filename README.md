# PassGuard

A command-line password strength checker written in Python. It scores a password, rates it Weak, Medium or Strong, and explains how to improve it.

## Features
- Hidden password input using `getpass`
- Length and character variety checks
- Common password detection
- Colour-coded strength bar with clear tips
- Unit tests
- No third-party packages

## Usage
   git clone https://github.com/Tabia-Babar/Passguard.git
   cd Passguard
   python passguard.py

## Tests
    python -m unittest -v

## Scoring
| Rule | Points |
|---|---|
| 8-11 characters | 1 |
| 12 or more characters | 2 |
| Lowercase, uppercase, digit, symbol | 1 each |

**Weak:** under 8 characters, or 3 points and below. **Medium:** 4. **Strong:** 5-6.
A password found in `common.txt` scores 0.

## Legal and ethical note
Scanning or attacking systems you do not own or have written permission to test is illegal. This project only runs on your own machine. The password is never printed or saved. Use sample passwords only.

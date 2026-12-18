import math
import unittest

from passguard import (
    estimate_entropy,
    find_common_words,
    format_duration,
    has_keyboard_sequence,
    has_repeats,
    has_year,
    rate,
    time_to_guess,
)

COMMON = {"password", "123456", "qwerty", "welcome", "admin", "letmein"}


class TestRate(unittest.TestCase):
    """Week 1 tests (scores must not change unless a new check applies)."""

    def test_short_simple_is_weak(self):
        self.assertEqual(rate("abc123")[1], "Weak")

    def test_short_mixed_is_still_weak(self):
        self.assertEqual(rate("Ab1!")[1], "Weak")

    def test_medium(self):
        # Week 1 used "Summer2024", but it now contains a year (Week 2 check),
        # so a pattern-free medium example is used instead.
        self.assertEqual(rate("Summer#Wind")[1], "Medium")

    def test_long_mixed_is_strong(self):
        self.assertEqual(rate("Blue-Tiger_Runs#42")[1], "Strong")

    def test_common_password_scores_zero(self):
        self.assertEqual(rate("password", {"password"})[0], 0)

    def test_missing_symbol_gives_tip(self):
        self.assertIn("Add at least one symbol.", rate("Summer2024")[2])


class TestEntropy(unittest.TestCase):
    def test_lowercase_only(self):
        self.assertEqual(estimate_entropy("abcdefgh"), round(8 * math.log2(26), 1))

    def test_more_variety_means_more_entropy(self):
        self.assertGreater(estimate_entropy("abcdefgH"), estimate_entropy("abcdefgh"))

    def test_longer_means_more_entropy(self):
        self.assertGreater(estimate_entropy("aA1!aA1!aA1!"), estimate_entropy("aA1!"))

    def test_empty_is_zero(self):
        self.assertEqual(estimate_entropy(""), 0.0)


class TestPatterns(unittest.TestCase):
    def test_common_word_found_case_insensitive(self):
        self.assertIn("password", find_common_words("MyPassWord", COMMON))

    def test_keyboard_sequence_forward_and_reverse(self):
        self.assertTrue(has_keyboard_sequence("xxQWERTYxx"))
        self.assertTrue(has_keyboard_sequence("a4321b"))
        self.assertFalse(has_keyboard_sequence("Tr0ub4dor&3"))

    def test_repeats(self):
        self.assertTrue(has_repeats("hellooo1"))
        self.assertFalse(has_repeats("hello12"))

    def test_year(self):
        self.assertTrue(has_year("Sara2004"))
        self.assertFalse(has_year("abc12345def"))


class TestWeek2Scoring(unittest.TestCase):
    def test_password2024_flagged_for_word_and_year(self):
        score, rating, tips = rate("Password2024!", COMMON)
        text = " ".join(tips)
        self.assertIn("common word", text)
        self.assertIn("year", text)
        self.assertEqual(rating, "Weak")

    def test_summer2024_now_flagged_for_year(self):
        score, rating, tips = rate("Summer2024")
        self.assertIn("year", " ".join(tips))
        self.assertLess(score, 4)

    def test_long_password_with_pattern_is_penalised(self):
        clean = rate("Zk7#mPq2Zx9!Lw", COMMON)[0]
        patterned = rate("Zk7#mPq2Zx9!Lw1111", COMMON)[0]
        self.assertLess(patterned, clean)

    def test_time_to_guess_plain_english(self):
        self.assertEqual(time_to_guess(10), "instantly")
        self.assertIn("year", format_duration(31_557_600 * 5))


if __name__ == "__main__":
    unittest.main()
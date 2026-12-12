import unittest

from passguard import rate


class TestRate(unittest.TestCase):
    def test_short_simple_is_weak(self):
        self.assertEqual(rate("abc123")[1], "Weak")

    def test_short_mixed_is_still_weak(self):
        self.assertEqual(rate("Ab1!")[1], "Weak")

    def test_medium(self):
        self.assertEqual(rate("Summer2024")[1], "Medium")

    def test_long_mixed_is_strong(self):
        self.assertEqual(rate("Blue-Tiger_Runs#42")[1], "Strong")

    def test_common_password_scores_zero(self):
        self.assertEqual(rate("password", {"password"})[0], 0)

    def test_missing_symbol_gives_tip(self):
        self.assertIn("Add at least one symbol.", rate("Summer2024")[2])


if __name__ == "__main__":
    unittest.main()

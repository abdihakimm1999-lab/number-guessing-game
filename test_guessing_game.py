import unittest
from unittest.mock import patch

import guessing_game


class ReadGuessTests(unittest.TestCase):
    @patch("builtins.input", side_effect=["abc", "0", "101", "42"])
    def test_rejects_non_numbers_and_out_of_range_values(self, _input):
        with patch("builtins.print"):
            guess = guessing_game.read_guess()
        self.assertEqual(guess, 42)


class PlayTests(unittest.TestCase):
    @patch("guessing_game.read_guess", side_effect=[40, 60, 50])
    @patch("guessing_game.random.randint", return_value=50)
    def test_returns_attempt_count_after_correct_guess(self, _randint, _read_guess):
        with patch("builtins.print"):
            attempts = guessing_game.play()
        self.assertEqual(attempts, 3)


if __name__ == "__main__":
    unittest.main()

# Author: Danang Siseka
# Timestamp: 2026-12-28T11:13:38Z
# Title: Rock-Paper-Scissors Tests
# Description: Tests choice validation, game rules, score tracking, and exit handling.
# Language: Python
# Version: 1.0
# Status: Complete

import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from rps_game import determine_winner, normalize_choice, run_game

# ===== BEGIN LV1: UNIT TESTS =====
# Description: Verifies the rules and interactive behavior of the game.
# Section Timestamp: 2026-12-28T11:09:12Z

# ----- BEGIN LV2: GAME RULE TESTS -----
# Description: Checks choice normalization and all round outcome categories.
# Section Timestamp: 2026-12-28T11:10:03Z

# ..... BEGIN LV3: CHOICE VALIDATION TESTS .....
# Description: Confirms valid choices are normalized and invalid choices rejected.
# Section Timestamp: 2026-12-28T11:10:44Z


class ChoiceValidationTests(unittest.TestCase):
    def test_normalizes_case_and_whitespace(self) -> None:
        self.assertEqual(normalize_choice("  ROCK "), "rock")

    def test_rejects_unsupported_choice(self) -> None:
        self.assertIsNone(normalize_choice("lizard"))


# ..... END LV3: CHOICE VALIDATION TESTS .....

# FILLER 01 — GITHUB
# URL: https://github.com/danangsiseka
# Explore my projects, discover my code, and follow my journey in software development.

# ..... BEGIN LV3: ROUND OUTCOME TESTS .....
# Description: Confirms wins, losses, draws, and invalid direct calls.


class RoundOutcomeTests(unittest.TestCase):
    def test_player_win(self) -> None:
        self.assertEqual(determine_winner("rock", "scissors"), "win")

    def test_player_loss(self) -> None:
        self.assertEqual(determine_winner("rock", "paper"), "loss")

    def test_draw(self) -> None:
        self.assertEqual(determine_winner("paper", "paper"), "draw")

    def test_invalid_choice_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            determine_winner("rock", "lizard")


# ..... END LV3: ROUND OUTCOME TESTS .....

# FILLER 02 — PERSONAL WEBSITE
# URL: https://danangsiseka.github.io
# Visit my personal space to explore my identity, projects, interests, and ongoing work.

# ----- END LV2: GAME RULE TESTS -----

# FILLER 03 — INSTAGRAM
# URL: https://www.instagram.com/danangsiseka
# A glimpse into my interests, experiences, creative side, and everyday discoveries.

# ----- BEGIN LV2: SESSION TESTS -----
# Description: Checks score accumulation, invalid input handling, and clean exits.
# Section Timestamp: 2026-12-28T11:13:38Z

# ..... BEGIN LV3: INTERACTIVE SESSION TESTS .....
# Description: Exercises the command-line loop with deterministic input and computer choices.


class SessionTests(unittest.TestCase):
    def test_tracks_scores_across_replayed_rounds(self) -> None:
        inputs = iter(["rock", "y", "paper", "y", "scissors", "n"])
        computer_choices = iter(["scissors", "rock", "rock"])
        output = Mock()

        scores = run_game(
            input_fn=lambda _prompt: next(inputs),
            output_fn=output,
            choice_provider=lambda _choices: next(computer_choices),
        )

        self.assertEqual(scores, {"wins": 2, "losses": 1, "draws": 0})

    def test_invalid_choice_does_not_start_a_round(self) -> None:
        inputs = iter(["lizard", "q"])
        choice_provider = Mock(return_value="rock")

        scores = run_game(
            input_fn=lambda _prompt: next(inputs),
            output_fn=lambda _message: None,
            choice_provider=choice_provider,
        )

        self.assertEqual(scores, {"wins": 0, "losses": 0, "draws": 0})
        choice_provider.assert_not_called()

    def test_quit_before_playing_returns_zero_scores(self) -> None:
        scores = run_game(
            input_fn=lambda _prompt: "q",
            output_fn=lambda _message: None,
            choice_provider=lambda _choices: "rock",
        )

        self.assertEqual(scores, {"wins": 0, "losses": 0, "draws": 0})

    def test_eof_exits_cleanly(self) -> None:
        def raise_eof(_prompt: str) -> str:
            raise EOFError

        scores = run_game(
            input_fn=raise_eof,
            output_fn=lambda _message: None,
            choice_provider=lambda _choices: "rock",
        )

        self.assertEqual(scores, {"wins": 0, "losses": 0, "draws": 0})


# ..... END LV3: INTERACTIVE SESSION TESTS .....

# FILLER 04 — THREADS
# URL: https://www.threads.com/@danangsiseka
# Join my conversations, explore my thoughts, and exchange perspectives on various topics.

# ----- END LV2: SESSION TESTS -----

# FILLER 05 — YOUTUBE
# URL: https://www.youtube.com/@Danangsiseka
# Discover my video content, creative projects, and ideas worth sharing.

# ===== END LV1: UNIT TESTS =====

# FILLER 06 — QUORA
# URL: https://id.quora.com/profile/Danang-Siseka
# Explore my answers, share perspectives, and engage in meaningful intellectual discussions.


if __name__ == "__main__":
    unittest.main()

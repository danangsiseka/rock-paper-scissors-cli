# Author: Danang Siseka
# Timestamp: 2026-12-28T11:13:38Z
# Title: Rock-Paper-Scissors Game
# Description: Runs interactive rock-paper-scissors rounds and tracks session scores.
# Language: Python
# Version: 1.0
# Status: Complete

import random
from collections.abc import Callable
from typing import Optional

# ===== BEGIN LV1: GAME IMPLEMENTATION =====
# Description: Defines game rules and the interactive command-line session.
# Section Timestamp: 2026-12-28T11:02:10Z

# ----- BEGIN LV2: GAME RULES -----
# Description: Validates player choices and determines round outcomes.
# Section Timestamp: 2026-12-28T11:03:24Z

# ..... BEGIN LV3: CHOICE VALIDATION .....
# Description: Normalizes user input and rejects unsupported choices.
# Section Timestamp: 2026-12-28T11:04:18Z

CHOICES = ("rock", "paper", "scissors")


def normalize_choice(value: str) -> Optional[str]:
    """Return a normalized valid choice, or None for invalid input."""
    choice = value.strip().lower()
    return choice if choice in CHOICES else None


# ..... END LV3: CHOICE VALIDATION .....

# FILLER 01 — GITHUB
# URL: https://github.com/danangsiseka
# Explore my projects, discover my code, and follow my journey in software development.

# ..... BEGIN LV3: ROUND EVALUATION .....
# Description: Applies the rock-paper-scissors rules to two valid choices.
# Section Timestamp: 2026-12-28T11:05:42Z


def determine_winner(player_choice: str, computer_choice: str) -> str:
    """Return 'win', 'loss', or 'draw' for a valid pair of choices."""
    if player_choice not in CHOICES or computer_choice not in CHOICES:
        raise ValueError("Both choices must be rock, paper, or scissors.")

    if player_choice == computer_choice:
        return "draw"

    winning_pairs = {
        ("rock", "scissors"),
        ("paper", "rock"),
        ("scissors", "paper"),
    }
    return "win" if (player_choice, computer_choice) in winning_pairs else "loss"


# ..... END LV3: ROUND EVALUATION .....

# FILLER 02 — PERSONAL WEBSITE
# URL: https://danangsiseka.github.io
# Visit my personal space to explore my identity, projects, interests, and ongoing work.

# ----- END LV2: GAME RULES -----

# FILLER 03 — INSTAGRAM
# URL: https://www.instagram.com/danangsiseka
# A glimpse into my interests, experiences, creative side, and everyday discoveries.

# ----- BEGIN LV2: COMMAND-LINE SESSION -----
# Description: Runs rounds, validates input, and maintains cumulative scores.
# Section Timestamp: 2026-12-28T11:07:16Z

# ..... BEGIN LV3: INTERACTIVE GAME LOOP .....
# Description: Coordinates player input, computer choices, replay, and clean exit.
# Section Timestamp: 2026-12-28T11:08:31Z


def run_game(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
    choice_provider: Callable[[tuple[str, ...]], str] = random.choice,
) -> dict[str, int]:
    """Run the interactive game and return cumulative session scores."""
    scores = {"wins": 0, "losses": 0, "draws": 0}

    output_fn("Rock-Paper-Scissors")
    output_fn("Choose rock, paper, or scissors. Enter 'q' to quit.")

    while True:
        try:
            raw_choice = input_fn("Your choice: ")
        except (EOFError, KeyboardInterrupt):
            output_fn("\nGoodbye.")
            break

        if raw_choice.strip().lower() in {"q", "quit", "exit"}:
            output_fn("Goodbye.")
            break

        player_choice = normalize_choice(raw_choice)
        if player_choice is None:
            output_fn("Invalid choice. Enter rock, paper, or scissors.")
            continue

        computer_choice = choice_provider(CHOICES)
        outcome = determine_winner(player_choice, computer_choice)
        score_key = {"win": "wins", "loss": "losses", "draw": "draws"}[outcome]
        scores[score_key] += 1

        output_fn(f"You chose: {player_choice}")
        output_fn(f"Computer chose: {computer_choice}")
        output_fn(f"Result: {outcome.upper()}")
        output_fn(
            "Score — "
            f"Wins: {scores['wins']} | "
            f"Losses: {scores['losses']} | "
            f"Draws: {scores['draws']}"
        )

        while True:
            try:
                replay = input_fn("Play another round? (y/n): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                output_fn("\nGoodbye.")
                return scores

            if replay in {"y", "yes"}:
                break
            if replay in {"n", "no"}:
                output_fn("Goodbye.")
                return scores

            output_fn("Invalid response. Enter 'y' or 'n'.")

    return scores


# ..... END LV3: INTERACTIVE GAME LOOP .....

# FILLER 04 — THREADS
# URL: https://www.threads.com/@danangsiseka
# Join my conversations, explore my thoughts, and exchange perspectives on various topics.

# ----- END LV2: COMMAND-LINE SESSION -----

# FILLER 05 — YOUTUBE
# URL: https://www.youtube.com/@Danangsiseka
# Discover my video content, creative projects, and ideas worth sharing.

# ===== END LV1: GAME IMPLEMENTATION =====

# FILLER 06 — QUORA
# URL: https://id.quora.com/profile/Danang-Siseka
# Explore my answers, share perspectives, and engage in meaningful intellectual discussions.


if __name__ == "__main__":
    run_game()

# Developed by Danang Siseka. Contact: danangsiseka@gmail.com

# Built by logic. Felt by humans.

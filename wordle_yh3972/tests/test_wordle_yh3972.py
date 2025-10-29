import pytest
from wordle_yh3972 import validate_guess, check_guess

WORD_LIST = [
    "crane", "apple", "hello", "world", "python",
    "house", "water", "light", "music", "dream",
    "happy", "smile", "peace", "heart", "brain",
    "table", "chair", "phone", "paper", "green",
]


def test_validate_guess():
    """Validate behaviour across correct inputs, invalid shapes, and types."""
    valid_samples = ["crane", "apple", "hello"]
    invalid_lengths = ["dog", "cranium", ""]
    invalid_case = ["CRANE", "Crane"]
    invalid_chars = ["cran3", "cran!", "cr ne"]
    invalid_types = [123, None, ["crane"]]

    for word in valid_samples:
        assert validate_guess(word) is True

    for word in invalid_lengths + invalid_case + invalid_chars + invalid_types:
        assert validate_guess(word) is False


def test_check_guess_basic():
    """Cover perfect, zero, mixed matches plus mismatched lengths."""
    scenarios = [
        (
            "crane",
            "crane",
            [('c', 'green'), ('r', 'green'), ('a', 'green'), ('n', 'green'), ('e', 'green')],
        ),
        (
            "crane",
            "blimp",
            [('b', 'gray'), ('l', 'gray'), ('i', 'gray'), ('m', 'gray'), ('p', 'gray')],
        ),
        (
            "crane",
            "react",
            [('r', 'yellow'), ('e', 'yellow'), ('a', 'green'), ('c', 'yellow'), ('t', 'gray')],
        ),
        (
            "world",
            "lower",
            [('l', 'yellow'), ('o', 'green'), ('w', 'yellow'), ('e', 'gray'), ('r', 'yellow')],
        ),
    ]

    for secret, guess, expected in scenarios:
        assert check_guess(secret, guess) == expected

    assert check_guess("crane", "dog") == []

# wordle_yh3972

A Python package for Wordle helper functions

## Installation

```bash
pip install wordle_yh3972
```

## Usage

```python
from wordle_yh3972 import validate_guess, check_guess, calculate_game_score

# Validate a guess
validate_guess("crane")  # True

# Check guess against secret word
check_guess("crane", "react")  # Returns color hints

# Calculate score
calculate_game_score(3)  # Returns score based on guesses used
```

## License

MIT

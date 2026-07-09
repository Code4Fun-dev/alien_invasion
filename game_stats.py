import json

class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()

        # High score should never be reset. Load it from file on startup.
        self.high_score = self._load_high_score()

    def _load_high_score(self):
        """Load high score from a file, or return 0 if the file doesn`t exist."""
        try:
            with open('high_score.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            # First time playing, no file exists yet.
            return 0
        
    def save_high_score(self):
        with open('high_score.json', 'w') as f:
            json.dump(self.high_score, f)


    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
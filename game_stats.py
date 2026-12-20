class GameStats:
    def __init__(self, ai_settings) -> None:
        self.settings = ai_settings
        self.reset_stats()
        self.game_active = False
        self.high_score = 0
        self.coins = 0

    def reset_stats(self) -> None:
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

import pygame.font
from pygame.sprite import Group
from ship import Ship


class Scoreboard:
    def __init__(self, ai_settings, screen, stats, store=None) -> None:
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.ai_settings = ai_settings
        self.stats = stats
        self.store = store

        self.text_color = (240, 245, 255)
        self.font = pygame.font.SysFont(None, 36)

        self.prep_images()

    def prep_images(self) -> None:
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_coins()
        self.prep_ships()

    def prep_score(self) -> None:
        rounded_score = int(round(self.stats.score, -1))
        score_str = f"Score: {rounded_score:,}"
        self.score_image = self.font.render(score_str, True, self.text_color, self.ai_settings.bg_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self) -> None:
        high_score = int(round(self.stats.high_score, -1))
        high_score_str = f"Best: {high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, self.text_color, self.ai_settings.bg_color)
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = 20

    def prep_level(self) -> None:
        level_str = f"Lvl: {self.stats.level}"
        self.level_image = self.font.render(level_str, True, self.text_color, self.ai_settings.bg_color)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 8

    def prep_coins(self) -> None:
        coins_str = f"Coins: {self.stats.coins}"
        self.coins_image = self.font.render(coins_str, True, (255, 215, 0), self.ai_settings.bg_color)
        self.coins_rect = self.coins_image.get_rect()
        self.coins_rect.right = self.score_rect.right
        self.coins_rect.top = self.level_rect.bottom + 8

    def prep_ships(self) -> None:
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_settings, self.screen)
            ship.rect.x = 10 + ship_number * ship.rect.width
            ship.rect.y = 10
            self.ships.add(ship)

    def show_score(self) -> None:
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.coins_image, self.coins_rect)
        self.ships.draw(self.screen)

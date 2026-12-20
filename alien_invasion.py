import pygame
from pygame.sprite import Group

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from store_inventory import StoreInventory
import game_functions as gf


class AlienInvasion:
    def __init__(self) -> None:
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Alien Invasion - TeamX")
        self.clock = pygame.time.Clock()

        self.stats = GameStats(self.settings)
        self.store = StoreInventory()
        self.store.apply_to_settings(self.settings)

        self.sb = Scoreboard(self.settings, self.screen, self.stats, self.store)
        self.play_button = Button(self.screen, "Play")

        self.ship = Ship(self.settings, self.screen)
        self.bullets = Group()
        self.aliens = Group()

        self.store_open = False
        self.status_message = "B: Mağaza | Space: Atəş | P: Pauza"

        gf.create_fleet(self.settings, self.screen, self.ship, self.aliens)

    def run_game(self) -> None:
        while True:
            gf.check_events(self)
            if self.stats.game_active and not self.store_open:
                self.ship.update()
                gf.update_bullets(self)
                gf.update_aliens(self)
            gf.update_screen(self)
            self.clock.tick(getattr(self.settings, "fps", 60))


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()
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
        self.alien_bullets = Group()
        self.boss_group = Group()

        self.store_open = False
        self.inventory_open = False
        self.store_page = 0
        self.inventory_page = 0
        self.game_over = False
        self.blood_drops = []
        self.last_alien_shot_time = pygame.time.get_ticks()
        self.menu_buttons = {}
        self.status_message = "B: Store | I: Inventory | Space: Fire | Q: Quit"

        gf.create_fleet(self.settings, self.screen, self.ship, self.aliens, self.stats, self.boss_group)

    def run_game(self) -> None:
        while True:
            gf.check_events(self)
            paused = self.store_open or self.inventory_open
            if self.stats.game_active and not paused and not self.game_over:
                self.ship.update()
                gf.update_bullets(self)
                gf.update_aliens(self)
                gf.update_boss(self)
                gf.update_enemy_bullets(self)
            elif not self.stats.game_active and not self.game_over and not paused:
                gf.update_menu_background(self)
            elif self.game_over and not paused:
                gf.update_blood_rain(self)
            gf.update_screen(self)
            self.clock.tick(getattr(self.settings, "fps", 60))


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()

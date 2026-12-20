import unittest
import pygame

from settings import Settings
from game_stats import GameStats
from alien import Alien
from store_inventory import StoreInventory


class _Ctx:
    def __init__(self, settings, screen):
        self.settings = settings
        self.screen = screen


class TestAlienInvasion(unittest.TestCase):
    """Alien Invasion ve magaza/inventar ssenarisi ucun unit testler."""

    def setUp(self) -> None:
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((800, 600))
        self.stats = GameStats(self.settings)
        self.store = StoreInventory()
        self.store.apply_to_settings(self.settings)

    def test_increase_speed_scales_values(self) -> None:
        old_speed = self.settings.alien_speed_factor
        old_points = self.settings.alien_points
        old_coins = self.settings.alien_coins
        self.settings.increase_speed()
        self.assertGreater(self.settings.alien_speed_factor, old_speed)
        self.assertGreater(self.settings.alien_points, old_points)
        self.assertGreater(self.settings.alien_coins, old_coins)

    def test_reset_stats_sets_initial_values(self) -> None:
        self.stats.ships_left = 1
        self.stats.score = 500
        self.stats.level = 4
        self.stats.reset_stats()
        self.assertEqual(self.stats.ships_left, self.settings.ship_limit)
        self.assertEqual(self.stats.score, 0)
        self.assertEqual(self.stats.level, 1)

    def test_alien_check_edges(self) -> None:
        alien = Alien(_Ctx(self.settings, self.screen))
        self.assertFalse(alien.check_edges())
        alien.rect.right = self.screen.get_rect().right
        self.assertTrue(alien.check_edges())

    def test_store_buy_equip_and_upgrades(self) -> None:
        self.stats.coins = 100000

        ok_bg = self.store.buy_item(
            "bg_crimson", self.settings.store_items["bg_crimson"], self.stats, self.settings
        )
        self.assertTrue(ok_bg)
        self.assertIn("bg_crimson", self.store.owned_items)
        self.assertEqual(self.settings.bg_theme, "crimson")

        ok_dmg = self.store.buy_item(
            "dmg_lv1", self.settings.store_items["dmg_lv1"], self.stats, self.settings
        )
        self.assertTrue(ok_dmg)
        self.assertEqual(self.settings.bullet_damage, self.settings.base_bullet_damage + 1)

        ships_before = self.stats.ships_left
        ok_hp = self.store.buy_item(
            "hp_lv1", self.settings.store_items["hp_lv1"], self.stats, self.settings
        )
        self.assertTrue(ok_hp)
        self.assertEqual(self.stats.ships_left, ships_before + 1)

        ok_ship = self.store.buy_item(
            "ship_resad", self.settings.store_items["ship_resad"], self.stats, self.settings
        )
        self.assertTrue(ok_ship)
        self.assertEqual(self.settings.ship_image, "assets/resad.png")

        self.assertTrue(self.store.equip_item("ship_resad", self.settings.store_items, self.settings))
        self.assertIsNone(self.settings.ship_image)


if __name__ == "__main__":
    unittest.main()

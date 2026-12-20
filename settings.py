class Settings:
    def __init__(self) -> None:
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (15, 18, 35)
        self.fps = 60

        self.ship_limit = 3
        self.ship_color = (220, 225, 235)

        self.bullet_width = 4
        self.bullet_height = 16
        self.bullets_allowed = 5
        self.bullet_damage = 1
        self.bullet_color_mode = "alternate_yr"

        self.fleet_drop_speed = 12
        self.alien_points = 50
        self.alien_coins = 10

        self.speedup_scale = 1.15
        self.score_scale = 1.5

        self.ship_speed_factor = 1.5
        self.bullet_speed_factor = 3.0
        self.alien_speed_factor = 1.0

        self.store_items = {
            "bg_crimson": {"name": "Qırmızı Kosmos Fonu", "category": "bg", "cost": 60, "value": (45, 12, 20)},
            "bg_emerald": {"name": "Zümrüd Fon", "category": "bg", "cost": 100, "value": (10, 38, 32)},
            "ship_gold": {"name": "Qızılı Gəmi", "category": "ship", "cost": 80, "value": (255, 215, 0)},
            "ship_cyan": {"name": "Neon Mavi Gəmi", "category": "ship", "cost": 120, "value": (0, 220, 255)},
            "bullet_dmg_2": {"name": "Güllə Gücü +1", "category": "damage", "cost": 90, "value": 1},
            "hp_up": {"name": "Əlavə Can (+1)", "category": "hp", "cost": 110, "value": 1},
        }
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self) -> None:
        self.ship_speed_factor = 5.5
        self.bullet_speed_factor = 9.0
        self.alien_speed_factor = 1.8
        self.alien_points = 50
        self.alien_coins = 10

    def increase_speed(self) -> None:
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
        self.alien_coins = int(self.alien_coins * 1.2)

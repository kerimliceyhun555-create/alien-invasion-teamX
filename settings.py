class Settings:
    def __init__(self) -> None:
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (15, 18, 35)
        self.fps = 60

        self.ship_limit = 3
        self.ship_color = (220, 225, 235)
        self.ship_width = 60
        self.ship_height = 60

        self.bullet_width = 4
        self.bullet_height = 16
        self.bullets_allowed = 5
        self.bullet_damage = 1
        self.bullet_color = (255, 200, 0)
        self.bullet_color_mode = "alternate_yr"

        self.alien_width = 55
        self.alien_height = 45
        self.fleet_drop_speed = 12
        self.fleet_direction = 1
        self.alien_points = 50
        self.alien_coins = 10

        self.alien_bullet_speed = 5.0
        self.alien_bullet_width = 4
        self.alien_bullet_height = 14
        self.alien_bullet_color = (255, 60, 90)
        self.alien_bullets_allowed = 3
        self.alien_fire_delay = 500

        self.speedup_scale = 1.15
        self.score_scale = 1.5

        self.ship_speed_factor = 1.5
        self.bullet_speed = 8.0
        self.bullet_speed_factor = 3.0
        self.alien_speed = 4.5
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
        self.bullet_speed = 9.0
        self.alien_speed_factor = 1.8
        self.alien_speed = 1.8
        self.fleet_direction = 1
        self.alien_points = 50
        self.alien_coins = 10

    def increase_speed(self) -> None:
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.bullet_speed = self.bullet_speed_factor
        self.alien_speed_factor *= self.speedup_scale
        self.alien_speed = self.alien_speed_factor
        self.alien_points = int(self.alien_points * self.score_scale)
        self.alien_coins = int(self.alien_coins * 1.2)
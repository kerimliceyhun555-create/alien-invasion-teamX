class Settings:
    def __init__(self) -> None:
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (15, 18, 35)
        self.bg_theme = "default"
        self.fps = 60

        self.ship_limit = 3
        self.base_ship_limit = 3
        self.ship_color = None
        self.ship_image = None
        self.ship_width = 60
        self.ship_height = 60

        self.bullet_width = 4
        self.bullet_height = 16
        self.bullets_allowed = 5
        self.base_bullets_allowed = 5
        self.bullet_damage = 1
        self.base_bullet_damage = 1
        self.bullet_color = (255, 200, 0)
        self.bullet_color_mode = "alternate_yr"

        self.alien_width = 55
        self.alien_height = 45
        self.alien_count_base = 12
        self.alien_spawn_jitter = 26
        self.fleet_drop_speed = 12
        self.fleet_direction = 1
        self.alien_points = 50
        self.alien_coins = 140

        self.alien_bullet_speed = 4.6
        self.alien_bullet_width = 5
        self.alien_bullet_height = 15
        self.alien_bullet_color = (255, 60, 90)
        self.alien_bullets_allowed = 6
        self.alien_fire_delay = 950

        self.boss_width = 150
        self.boss_height = 95
        self.boss_image = "assets/boss.png"
        self.boss_base_hp = 18
        self.boss_hp_per_level = 12
        self.boss_fire_delay = 700
        self.boss_points = 1200
        self.boss_coins = 1500

        self.speedup_scale = 1.15
        self.score_scale = 1.5

        self.ship_speed_factor = 1.5
        self.base_ship_speed_factor = 5.5
        self.bullet_speed = 8.0
        self.bullet_speed_factor = 3.0
        self.alien_speed = 4.5
        self.alien_speed_factor = 1.0

        self.store_items = {
            # Ships (10 items)
            "ship_resad": {"name": "Resad Ship", "category": "ship", "cost": 10000, "value": (220, 225, 235), "image": "assets/resad.png"},
            "ship_fuad": {"name": "Fuad Ship", "category": "ship", "cost": 12000, "value": (255, 215, 0), "image": "assets/fuad.png"},
            "ship_ceyhun": {"name": "Ceyhun Ship", "category": "ship", "cost": 15000, "value": (0, 220, 255), "image": "assets/ceyhun.png"},
            "ship_mehemmed": {"name": "Mehemmed Ship", "category": "ship", "cost": 18000, "value": (255, 70, 90), "image": "assets/mehemmed.png"},
            "ship_neon_cyan": {"name": "Neon Cyan Ship", "category": "ship", "cost": 11000, "value": (0, 255, 230), "image": None},
            "ship_royal_gold": {"name": "Royal Gold Ship", "category": "ship", "cost": 14000, "value": (255, 195, 35), "image": None},
            "ship_crimson_fury": {"name": "Crimson Fury Ship", "category": "ship", "cost": 16000, "value": (255, 45, 75), "image": None},
            "ship_emerald_pulse": {"name": "Emerald Pulse Ship", "category": "ship", "cost": 17000, "value": (30, 255, 145), "image": None},
            "ship_violet_ghost": {"name": "Violet Ghost Ship", "category": "ship", "cost": 19000, "value": (185, 95, 255), "image": None},
            "ship_arctic_white": {"name": "Arctic White Ship", "category": "ship", "cost": 21000, "value": (245, 250, 255), "image": None},

            # Backgrounds - procedural themes (8 items)
            "bg_crimson": {"name": "Crimson Nebula BG", "category": "bg", "cost": 11000, "value": (32, 6, 14), "theme": "crimson"},
            "bg_emerald": {"name": "Emerald Aurora BG", "category": "bg", "cost": 13000, "value": (6, 28, 24), "theme": "emerald"},
            "bg_violet": {"name": "Violet Galaxy BG", "category": "bg", "cost": 15000, "value": (20, 10, 42), "theme": "violet"},
            "bg_amber": {"name": "Solar Corona BG", "category": "bg", "cost": 17000, "value": (38, 18, 6), "theme": "amber"},
            "bg_cyan": {"name": "Arctic Grid BG", "category": "bg", "cost": 19000, "value": (6, 26, 40), "theme": "cyan"},
            "bg_void": {"name": "Deep Void BG", "category": "bg", "cost": 21000, "value": (5, 7, 16), "theme": "default"},
            "bg_rose": {"name": "Rose Rings BG", "category": "bg", "cost": 23000, "value": (42, 10, 28), "theme": "crimson"},
            "bg_hyperion": {"name": "Hyperion Wave BG", "category": "bg", "cost": 25000, "value": (14, 34, 28), "theme": "emerald"},

            # Leveled Upgrades: each level +10000 more expensive than previous (12 items)
            "dmg_lv1": {"name": "Bullet Damage Lv.1 (+1)", "category": "damage", "cost": 10000, "value": 1},
            "dmg_lv2": {"name": "Bullet Damage Lv.2 (+2)", "category": "damage", "cost": 20000, "value": 2},
            "dmg_lv3": {"name": "Bullet Damage Lv.3 (+3)", "category": "damage", "cost": 30000, "value": 3},

            "hp_lv1": {"name": "Extra Life Lv.1 (+1)", "category": "hp", "cost": 10000, "value": 1},
            "hp_lv2": {"name": "Extra Life Lv.2 (+2)", "category": "hp", "cost": 20000, "value": 2},
            "hp_lv3": {"name": "Extra Life Lv.3 (+3)", "category": "hp", "cost": 30000, "value": 3},

            "ammo_lv1": {"name": "Max Bullets Lv.1 (+2)", "category": "ammo", "cost": 10000, "value": 2},
            "ammo_lv2": {"name": "Max Bullets Lv.2 (+4)", "category": "ammo", "cost": 20000, "value": 4},
            "ammo_lv3": {"name": "Max Bullets Lv.3 (+6)", "category": "ammo", "cost": 30000, "value": 6},

            "spd_lv1": {"name": "Ship Speed Lv.1 (+1.0)", "category": "speed", "cost": 10000, "value": 1.0},
            "spd_lv2": {"name": "Ship Speed Lv.2 (+2.0)", "category": "speed", "cost": 20000, "value": 2.0},
            "spd_lv3": {"name": "Ship Speed Lv.3 (+3.0)", "category": "speed", "cost": 30000, "value": 3.0},
        }
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self) -> None:
        self.ship_speed_factor = self.base_ship_speed_factor
        self.bullet_speed_factor = 9.0
        self.bullet_speed = 9.0
        self.alien_speed_factor = 1.6
        self.alien_speed = 1.6
        self.fleet_direction = 1
        self.alien_points = 50
        self.alien_coins = 140
        self.boss_coins = 1500

    def increase_speed(self) -> None:
        self.base_ship_speed_factor *= self.speedup_scale
        self.ship_speed_factor = self.base_ship_speed_factor
        self.bullet_speed_factor *= self.speedup_scale
        self.bullet_speed = self.bullet_speed_factor
        self.alien_speed_factor *= self.speedup_scale
        self.alien_speed = self.alien_speed_factor
        self.alien_points = int(self.alien_points * self.score_scale)
        self.alien_coins = int(self.alien_coins * 1.65) + 120
        self.boss_coins = int(self.boss_coins * 1.8) + 800

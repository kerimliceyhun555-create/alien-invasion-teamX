class Settings:

    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (20, 24, 45)

        self.ship_limit = 3
        self.ship_speed_factor = 6.0
        self.ship_width = 60
        self.ship_height = 60

        self.bullet_speed = 8.0
        self.bullet_speed_factor = 8.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (255, 200, 0)
        self.bullets_allowed = 4

        self.alien_width = 55
        self.alien_height = 45
        self.alien_speed = 4.5
        self.fleet_drop_speed = 20.0
        self.fleet_direction = 1

        self.alien_bullet_speed = 5.0
        self.alien_bullet_width = 4
        self.alien_bullet_height = 14
        self.alien_bullet_color = (255, 60, 90)
        self.alien_bullets_allowed = 3
        self.alien_fire_delay = 500

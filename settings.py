class Settings:
    """Oyunun bütün tənzimləmələrini saxlayan sinif."""

    def __init__(self) -> None:
        """Oyunun başlanğıc parametrlərini təyin edir."""
        # Ekran parametrləri
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (20, 24, 45)

        # Gəmi parametrləri
        self.ship_speed_factor = 1.5

        # Güllə parametrləri
        self.bullet_speed_factor = 3.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (255, 200, 0)
        self.bullets_allowed = 3

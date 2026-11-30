import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Gəmidən atılan güllələri idarə edən sinif."""

    def __init__(self, ai_game) -> None:
        """Gəminin hazırkı mövqeyində güllə obyektini yaradır."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # Güllənin rəngini təyin edir (növbə ilə sarı və qırmızı).
        if hasattr(ai_game, "bullets") and len(ai_game.bullets) % 2 == 0:
            self.color = (255, 215, 0)  # Sarı
        else:
            self.color = (255, 0, 0)    # Qırmızı

        # Güllə düzbucaqlısını (0, 0) nöqtəsində yaradır və gəminin yuxarısına gətirir.
        self.rect = pygame.Rect(
            0, 0, self.settings.bullet_width, self.settings.bullet_height
        )
        self.rect.midtop = ai_game.ship.rect.midtop

        # Güllənin y mövqeyini onluq ədəd kimi saxlayır.
        self.y = float(self.rect.y)

    def update(self) -> None:
        """Gülləni ekranda yuxarı hərəkət etdirir."""
        # Güllənin y mövqeyini yeniləyir.
        self.y -= self.settings.bullet_speed
        # Düzbucaqlının mövqeyini yeniləyir.
        self.rect.y = self.y

    def draw_bullet(self) -> None:
        """Gülləni ekranda çəkir."""
        pygame.draw.rect(self.screen, self.color, self.rect)

import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Gəmidən atılan güllələri idarə edən sinif."""

    def __init__(self, ai_settings, screen, ship, bullets=None) -> None:
        """Güllə obyektini gəminin mövqeyində yaradır."""
        super().__init__()
        self.screen = screen

        # Güllə düzbucaqlısını (0, 0) nöqtəsində yaradır və gəminin yuxarısına gətirir.
        self.rect = pygame.Rect(0, 0, ai_settings.bullet_width, ai_settings.bullet_height)
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top

        # Güllənin y mövqeyini onluq ədəd kimi saxlayır.
        self.y = float(self.rect.y)

        # Güllənin rəngini təyin edir (növbə ilə sarı və qırmızı).
        if bullets is not None and len(bullets) % 2 == 0:
            self.color = (255, 215, 0)  # Sarı
        elif bullets is not None:
            self.color = (255, 0, 0)    # Qırmızı
        else:
            self.color = ai_settings.bullet_color  # Ehtiyat rəng

        self.speed_factor = ai_settings.bullet_speed_factor

    def update(self) -> None:
        """Gülləni ekranda yuxarı hərəkət etdirir."""
        # Güllənin y mövqeyini yeniləyir.
        self.y -= self.speed_factor
        # Düzbucaqlının mövqeyini yeniləyir.
        self.rect.y = self.y

    def draw_bullet(self) -> None:
        """Gülləni ekranda çəkir."""
        pygame.draw.rect(self.screen, self.color, self.rect)

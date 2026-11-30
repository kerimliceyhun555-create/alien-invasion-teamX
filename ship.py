import pygame
from settings import Settings



class Ship:
    """Oyunçunun gəmisini, şəklini, mövqeyini və hərəkətini idarə edən sinif."""

    def __init__(self, ai_settings: Settings, screen: pygame.Surface) -> None:
        """Gəmini başladır və ekranın alt mərkəzində yerləşdirir."""
        self.screen = screen
        self.ai_settings = ai_settings

        # Gəmi şəklini yüklə və ölçüləndir (fayl yolunu öz qovluq/şəkil adına uyğunlaşdırın)
        image = pygame.image.load("assets/ship.png").convert_alpha()
        self.image = pygame.transform.scale(
            image, (ai_settings.ship_width, ai_settings.ship_height)
        )
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        # Gəmini ekranın alt mərkəzinə yerləşdir
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

        # Hamar hərəkət üçün üfüqi koordinatı kəsr (float) kimi saxla
        self.center = float(self.rect.centerx)

        # Hərəkət bayraqları
        self.moving_right = False
        self.moving_left = False

    def update(self) -> None:
        """Gəminin mövqeyini hərəkət bayraqlarına və ekran sərhədlərinə görə yeniləyir."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor
        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed_factor

        self.rect.centerx = int(self.center)

    def blitme(self) -> None:
        """Gəmini cari koordinatında ekranda çəkir."""
        self.screen.blit(self.image, self.rect)

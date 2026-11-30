import os
import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """Donanmadakı tək bir yadplanetlini təmsil edən sinif."""

    def __init__(self, ai_game):
        """Yadplanetlini başladır və başlanğıc mövqeyini təyin edir."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        alien_image_path = os.path.join("assets", "alien.png")
        if os.path.exists(alien_image_path):
            image = pygame.image.load(alien_image_path).convert_alpha()
            self.image = pygame.transform.scale(
                image, (self.settings.alien_width, self.settings.alien_height)
            )
        else:
            # assets/alien.png olmadıqda düşmən fiquru yaradır
            self.image = pygame.Surface(
                (self.settings.alien_width, self.settings.alien_height),
                pygame.SRCALPHA,
            )
            pygame.draw.rect(
                self.image,
                (120, 220, 90),
                (0, 6, self.settings.alien_width, self.settings.alien_height - 10),
                border_radius=10,
            )
            pygame.draw.circle(self.image, (20, 24, 45), (16, 20), 5)
            pygame.draw.circle(
                self.image, (20, 24, 45), (self.settings.alien_width - 16, 20), 5
            )

        self.rect = self.image.get_rect()

        # Hər yeni yadplanetlini ekranın yuxarı sol küncünə yaxın yerləşdir
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Yadplanetlinin dəqiq üfüqi mövqeyi
        self.x = float(self.rect.x)

    def check_edges(self):
        """Yadplanetli ekranın sağ və ya sol kənarına dəydikdə True qaytarır."""
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def update(self):
        """Yadplanetlini sağa və ya sola hərəkət etdirir."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = int(self.x)

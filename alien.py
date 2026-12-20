import os
import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """Donanmadakı tək bir yadplanetlini təmsil edən sinif."""

    def __init__(self, ai_game, hp: int = 1) -> None:
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        alien_w = getattr(self.settings, "alien_width", 48)
        alien_h = getattr(self.settings, "alien_height", 36)

        alien_image_path = os.path.join("assets", "alien.png")
        if os.path.exists(alien_image_path):
            image = pygame.image.load(alien_image_path).convert_alpha()
            self.image = pygame.transform.scale(image, (alien_w, alien_h))
        else:
            self.image = pygame.Surface((alien_w, alien_h), pygame.SRCALPHA)
            pygame.draw.rect(
                self.image,
                (120, 220, 90),
                (0, 6, alien_w, alien_h - 10),
                border_radius=10,
            )
            pygame.draw.circle(self.image, (20, 24, 45), (16, 20), 5)
            pygame.draw.circle(self.image, (20, 24, 45), (alien_w - 16, 20), 5)

        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)
        self.hp = hp
        self.max_hp = hp

    def check_edges(self) -> bool:
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def update(self) -> None:
        speed = getattr(
            self.settings,
            "alien_speed",
            getattr(self.settings, "alien_speed_factor", 1.0),
        )
        direction = getattr(self.settings, "fleet_direction", 1)
        self.x += speed * direction
        self.rect.x = int(self.x)

    def draw_alien(self) -> None:
        self.screen.blit(self.image, self.rect)
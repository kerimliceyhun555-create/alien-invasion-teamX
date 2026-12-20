import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    def __init__(self, ai_settings, screen, hp: int = 1) -> None:
        super().__init__()
        self.screen = screen
        self.settings = ai_settings

        self.image = pygame.image.load("images/alien.bmp")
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
        direction = getattr(self.settings, "fleet_direction", 1)
        self.x += self.settings.alien_speed_factor * direction
        self.rect.x = self.x

    def draw_alien(self) -> None:
        self.screen.blit(self.image, self.rect)

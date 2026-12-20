import os
import pygame
from settings import Settings


class Ship:
    def __init__(self, ai_settings: Settings, screen: pygame.Surface) -> None:
        self.screen = screen
        self.ai_settings = ai_settings

        image = pygame.image.load("assets/ship.png").convert_alpha()
        self.base_image = pygame.transform.scale(
            image, (ai_settings.ship_width, ai_settings.ship_height)
        )
        self.image = self.base_image.copy()
        self._applied_skin = None

        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

        self.center = float(self.rect.centerx)
        self.moving_right = False
        self.moving_left = False

    def apply_skin(self) -> None:
        ship_image_path = getattr(self.ai_settings, "ship_image", None)
        ship_color = getattr(self.ai_settings, "ship_color", None)
        skin_key = (ship_image_path, ship_color)
        if skin_key == self._applied_skin:
            return
        self._applied_skin = skin_key

        old_center = self.rect.centerx
        old_bottom = self.rect.bottom

        if ship_image_path and os.path.exists(ship_image_path):
            loaded = pygame.image.load(ship_image_path).convert_alpha()
            self.image = pygame.transform.scale(
                loaded, (self.ai_settings.ship_width, self.ai_settings.ship_height)
            )
        elif ship_color:
            tinted = self.base_image.copy()
            tint_surf = pygame.Surface(tinted.get_size(), pygame.SRCALPHA)
            tint_surf.fill((*ship_color[:3], 255))
            tinted.blit(tint_surf, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            self.image = tinted
        else:
            self.image = self.base_image.copy()

        self.rect = self.image.get_rect()
        self.rect.centerx = old_center
        self.rect.bottom = old_bottom

    def update(self) -> None:
        self.apply_skin()
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor
        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed_factor

        self.rect.centerx = int(self.center)

    def blitme(self) -> None:
        self.apply_skin()
        self.screen.blit(self.image, self.rect)

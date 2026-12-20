import os
import pygame
from pygame.sprite import Sprite


class Boss(Sprite):
    def __init__(self, ai_settings, screen, level: int) -> None:
        super().__init__()
        self.screen = screen
        self.settings = ai_settings
        self.level = max(3, level)

        w = getattr(ai_settings, "boss_width", 150)
        h = getattr(ai_settings, "boss_height", 95)

        boss_path = getattr(ai_settings, "boss_image", os.path.join("assets", "boss.png"))
        if boss_path and os.path.exists(boss_path):
            img = pygame.image.load(boss_path).convert_alpha()
            self.image = pygame.transform.scale(img, (w, h))
        else:
            self.image = pygame.Surface((w, h), pygame.SRCALPHA)
            pygame.draw.polygon(
                self.image,
                (170, 25, 55),
                [(0, 25), (w // 2, 0), (w, 25), (w - 18, h - 14), (18, h - 14)],
            )
            pygame.draw.rect(self.image, (255, 190, 40), (w // 2 - 24, 34, 48, 18), border_radius=6)
            pygame.draw.circle(self.image, (255, 60, 60), (w // 2 - 42, 46), 9)
            pygame.draw.circle(self.image, (255, 60, 60), (w // 2 + 42, 46), 9)

        self.rect = self.image.get_rect()
        screen_rect = screen.get_rect()
        self.rect.centerx = screen_rect.centerx
        self.rect.top = 75

        self.x = float(self.rect.x)
        self.direction = 1
        self.speed = min(5.2, 1.8 + (self.level // 3) * 0.65)

        base_hp = getattr(ai_settings, "boss_base_hp", 18)
        per_lvl = getattr(ai_settings, "boss_hp_per_level", 12)
        tier = self.level // 3
        self.max_hp = base_hp + (tier - 1) * per_lvl + (self.level * 2)
        self.hp = self.max_hp

        self.last_shot_time = pygame.time.get_ticks()
        base_delay = getattr(ai_settings, "boss_fire_delay", 700)
        self.fire_delay = max(240, base_delay - (tier - 1) * 90)

    def update(self) -> None:
        screen_rect = self.screen.get_rect()
        self.x += self.speed * self.direction
        if self.x <= 15:
            self.x = 15
            self.direction = 1
        elif self.x + self.rect.width >= screen_rect.right - 15:
            self.x = screen_rect.right - 15 - self.rect.width
            self.direction = -1
        self.rect.x = int(self.x)

    def draw(self) -> None:
        self.screen.blit(self.image, self.rect)
        bar_w = self.rect.width
        bar_h = 10
        bar_x = self.rect.x
        bar_y = max(4, self.rect.top - 16)
        pygame.draw.rect(self.screen, (50, 20, 30), (bar_x, bar_y, bar_w, bar_h))
        ratio = max(0.0, self.hp / max(1, self.max_hp))
        pygame.draw.rect(self.screen, (255, 55, 80), (bar_x, bar_y, int(bar_w * ratio), bar_h))

import sys
import pygame
from alien import Alien
from bullet import Bullet


class _Ctx:
    def __init__(self, settings, screen, ship=None):
        self.settings = settings
        self.screen = screen
        self.ship = ship


def _unpack(first, rest):
    if not rest:
        g = first
        settings = getattr(g, "settings", None) or getattr(g, "ai_settings", None)
        sb = getattr(g, "sb", None) or getattr(g, "scoreboard", None)
        return (
            settings,
            getattr(g, "screen", None),
            getattr(g, "stats", None),
            sb,
            getattr(g, "play_button", None),
            getattr(g, "ship", None),
            getattr(g, "aliens", None),
            getattr(g, "bullets", None),
        )
    ai_settings = first
    screen, stats, sb = rest[0], rest[1], rest[2]
    if len(rest) == 5:
        return ai_settings, screen, stats, sb, rest[3], rest[4], None, None
    return ai_settings, screen, stats, sb, None, rest[3], rest[4], rest[5]


def _center_ship(ship, screen):
    if hasattr(ship, "center_ship"):
        ship.center_ship()
        return
    r = screen.get_rect()
    ship.rect.centerx, ship.rect.bottom = r.centerx, r.bottom
    if hasattr(ship, "center"):
        ship.center = float(ship.rect.centerx)
    if hasattr(ship, "x"):
        ship.x = float(ship.rect.centerx)


def _create_bullet(ai_settings, screen, ship):
    ctx = _Ctx(ai_settings, screen, ship)
    for call in (
        lambda: Bullet(ctx),
        lambda: Bullet(ctx, ship),
        lambda: Bullet(ai_settings, screen, ship),
    ):
        try:
            return call()
        except TypeError:
            continue
    return Bullet(ctx)


def check_events(ai_settings, *rest):
    if not rest:
        ai_settings, screen, stats, sb, play_button, ship, aliens, bullets = _unpack(ai_settings, ())
    else:
        screen, stats, sb, play_button, ship, aliens, bullets = rest

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                ship.moving_right = True
            elif event.key == pygame.K_LEFT:
                ship.moving_left = True
            elif event.key == pygame.K_SPACE and len(bullets) < getattr(ai_settings, "bullets_allowed", 3):
                bullets.add(_create_bullet(ai_settings, screen, ship))
            elif event.key == pygame.K_q:
                pygame.quit()
                sys.exit()
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                ship.moving_right = False
            elif event.key == pygame.K_LEFT:
                ship.moving_left = False
        elif event.type == pygame.MOUSEBUTTONDOWN and play_button is not None:
            mx, my = pygame.mouse.get_pos()
            if play_button.rect.collidepoint(mx, my) and not stats.game_active:
                if hasattr(ai_settings, "initialize_dynamic_settings"):
                    ai_settings.initialize_dynamic_settings()
                pygame.mouse.set_visible(False)
                stats.reset_stats()
                stats.game_active = True
                if sb is not None:
                    sb.prep_images() if hasattr(sb, "prep_images") else sb.prep_score()
                aliens.empty()
                bullets.empty()
                create_fleet(ai_settings, screen, ship, aliens)
                _center_ship(ship, screen)


def create_fleet(ai_settings, screen, ship, aliens):
    ctx = _Ctx(ai_settings, screen, ship)
    sample = Alien(ctx)
    aw, ah = sample.rect.width, sample.rect.height
    cols = max(1, int((ai_settings.screen_width - 2 * aw) // (2 * aw)))
    rows = max(1, int((ai_settings.screen_height - 3 * ah - ship.rect.height) // (2 * ah)))
    for r in range(rows):
        for c in range(cols):
            alien = Alien(ctx)
            alien.x = aw + 2 * aw * c
            alien.rect.x = alien.x
            alien.rect.y = ah + 2 * ah * r
            aliens.add(alien)


def _ship_hit(ai_settings, screen, stats, sb, ship, aliens, bullets):
    if stats.ships_left > 0:
        stats.ships_left -= 1
        if sb is not None:
            sb.prep_images() if hasattr(sb, "prep_images") else sb.prep_ships()
        aliens.empty()
        bullets.empty()
        create_fleet(ai_settings, screen, ship, aliens)
        _center_ship(ship, screen)
        pygame.time.delay(500)
    else:
        stats.game_active = False
        pygame.mouse.set_visible(True)


def update_bullets(ai_settings, *rest):
    if not rest:
        ai_settings, screen, stats, sb, _, ship, aliens, bullets = _unpack(ai_settings, ())
    else:
        screen, stats, sb, ship, aliens, bullets = rest

    bullets.update()
    for b in bullets.copy():
        if b.rect.bottom <= 0:
            bullets.remove(b)

    collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
    if collisions:
        pts = getattr(ai_settings, "alien_points", 50)
        for hit in collisions.values():
            stats.score += pts * len(hit)
            stats.coins += len(hit) * 5
        if stats.score > stats.high_score:
            stats.high_score = stats.score
        if sb is not None:
            sb.prep_images() if hasattr(sb, "prep_images") else sb.prep_score()

    if len(aliens) == 0:
        bullets.empty()
        if hasattr(ai_settings, "increase_speed"):
            ai_settings.increase_speed()
        stats.level += 1
        if sb is not None:
            sb.prep_images() if hasattr(sb, "prep_images") else sb.prep_level()
        create_fleet(ai_settings, screen, ship, aliens)


def update_aliens(ai_settings, *rest):
    if not rest:
        ai_settings, screen, stats, sb, _, ship, aliens, bullets = _unpack(ai_settings, ())
    else:
        screen, stats, sb, ship, aliens, bullets = rest

    for alien in aliens.sprites():
        if hasattr(alien, "check_edges") and alien.check_edges():
            drop = getattr(ai_settings, "fleet_drop_speed", 10)
            for a in aliens.sprites():
                a.rect.y += drop
            ai_settings.fleet_direction *= -1
            break

    aliens.update()
    if pygame.sprite.spritecollideany(ship, aliens):
        _ship_hit(ai_settings, screen, stats, sb, ship, aliens, bullets)
        return

    bottom = screen.get_rect().bottom
    for alien in aliens.sprites():
        if alien.rect.bottom >= bottom:
            _ship_hit(ai_settings, screen, stats, sb, ship, aliens, bullets)
            break


def update_screen(ai_settings, *rest):
    if not rest:
        ai_settings, screen, stats, sb, play_button, ship, aliens, bullets = _unpack(ai_settings, ())
    else:
        screen, stats, sb, ship, aliens, bullets, play_button = rest

    screen.fill(ai_settings.bg_color)
    for b in bullets.sprites():
        b.draw_bullet()
    ship.blitme()
    aliens.draw(screen)
    if sb is not None:
        sb.show_score()
    if not stats.game_active and play_button is not None:
        play_button.draw_button()
    pygame.display.flip()

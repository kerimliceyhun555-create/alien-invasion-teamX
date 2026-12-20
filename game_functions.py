import math
import random
import sys
import pygame
from alien import Alien
from alien_bullet import AlienBullet
from boss import Boss
from bullet import Bullet


class _Ctx:
    def __init__(self, settings, screen, ship=None):
        self.settings = settings
        self.screen = screen
        self.ship = ship


_SPACE_THEMES = {
    "default": {
        "planet1": (65, 95, 165),
        "planet1_ring": (125, 165, 225),
        "planet2": (110, 75, 145),
        "star": (220, 235, 255),
        "meteor": (190, 230, 255),
    },
    "crimson": {
        "planet1": (215, 34, 48),
        "planet1_ring": (255, 175, 130),
        "planet2": (145, 18, 36),
        "star": (255, 210, 200),
        "meteor": (255, 110, 85),
    },
    "emerald": {
        "planet1": (35, 145, 115),
        "planet1_ring": (120, 235, 195),
        "planet2": (24, 88, 92),
        "star": (205, 255, 235),
        "meteor": (140, 255, 215),
    },
    "violet": {
        "planet1": (135, 65, 215),
        "planet1_ring": (210, 155, 255),
        "planet2": (85, 35, 145),
        "star": (235, 210, 255),
        "meteor": (215, 140, 255),
    },
    "amber": {
        "planet1": (225, 125, 35),
        "planet1_ring": (255, 210, 120),
        "planet2": (165, 78, 22),
        "star": (255, 235, 195),
        "meteor": (255, 185, 90),
    },
    "cyan": {
        "planet1": (35, 185, 215),
        "planet1_ring": (150, 240, 255),
        "planet2": (22, 110, 145),
        "star": (210, 250, 255),
        "meteor": (130, 240, 255),
    },
}

_NUM_KEYS = [
    pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5,
    pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9, pygame.K_0,
]


def _ensure_space_fx(game, width: int, height: int):
    if getattr(game, "_space_stars", None) is None:
        game._space_stars = [
            [
                random.randint(0, width),
                random.randint(0, height),
                random.choice([1, 2, 2, 3]),
                random.uniform(0.25, 1.15),
                random.uniform(0, 6.28),
            ]
            for _ in range(105)
        ]
    if getattr(game, "_shooting_stars", None) is None:
        game._shooting_stars = []
    if not hasattr(game, "_next_meteor_time"):
        game._next_meteor_time = pygame.time.get_ticks() + random.randint(1200, 2600)


def _draw_space_background(game, settings):
    screen = game.screen
    rect = screen.get_rect()
    theme_name = getattr(settings, "bg_theme", "default")
    pal = _SPACE_THEMES.get(theme_name, _SPACE_THEMES["default"])

    _ensure_space_fx(game, rect.width, rect.height)
    now = pygame.time.get_ticks()
    t = now * 0.002

    for star in game._space_stars:
        if theme_name == "emerald":
            star[1] -= star[3] * 0.45
            if star[1] < 0:
                star[0] = random.randint(0, rect.width)
                star[1] = rect.height + 4
        elif theme_name == "cyan":
            star[0] += star[3] * 0.65
            if star[0] > rect.width:
                star[0] = -4
                star[1] = random.randint(0, rect.height)
        else:
            star[1] += star[3] * 0.35
            if star[1] > rect.height:
                star[0] = random.randint(0, rect.width)
                star[1] = -4
        star[4] += 0.06
        twinkle = 0.55 + 0.45 * abs(math.sin(star[4]))
        c = tuple(min(255, int(ch * twinkle)) for ch in pal["star"])
        pygame.draw.circle(screen, c, (int(star[0]), int(star[1])), star[2])

    if theme_name == "crimson":
        nebula = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        for cx, cy, rad, col in (
            (int(rect.width * 0.22), int(rect.height * 0.28), 270, (145, 14, 28, 72)),
            (int(rect.width * 0.74), int(rect.height * 0.64), 320, (105, 8, 24, 64)),
            (int(rect.width * 0.52), int(rect.height * 0.22), 210, (215, 36, 48, 44)),
        ):
            pygame.draw.circle(nebula, col, (cx, cy), rad)
        screen.blit(nebula, (0, 0))
        p1 = (int(rect.width * 0.18), int(rect.height * 0.24))
        pygame.draw.circle(screen, (215, 34, 48), p1, 56)
        pygame.draw.ellipse(screen, (255, 175, 130), pygame.Rect(p1[0] - 96, p1[1] - 18, 192, 36), 3)

    elif theme_name == "emerald":
        aurora = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        for band in range(3):
            pts = []
            base_y = 140 + band * 130
            for x in range(0, rect.width + 40, 40):
                y = base_y + int(math.sin(x * 0.01 + t + band) * 42)
                pts.append((x, y))
            for x in range(rect.width, -40, -40):
                y = base_y + 46 + int(math.cos(x * 0.01 + t + band) * 32)
                pts.append((x, y))
            pygame.draw.polygon(aurora, (25, 210, 145, 36), pts)
        screen.blit(aurora, (0, 0))
        pygame.draw.circle(screen, (35, 165, 125), (int(rect.width * 0.85), int(rect.height * 0.22)), 48)
        pygame.draw.circle(screen, (110, 240, 195), (int(rect.width * 0.14), int(rect.height * 0.78)), 22)

    elif theme_name == "violet":
        cx, cy = int(rect.width * 0.5), int(rect.height * 0.45)
        for r, col in ((130, (95, 42, 165)), (185, (65, 28, 130)), (240, (45, 20, 95))):
            pygame.draw.ellipse(screen, col, pygame.Rect(cx - r, cy - int(r * 0.45), r * 2, int(r * 0.9)), 2)
        pygame.draw.circle(screen, (165, 85, 245), (cx, cy), 42)

    elif theme_name == "amber":
        sun = (int(rect.width * 0.8), int(rect.height * 0.25))
        glow = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        pygame.draw.circle(glow, (255, 145, 35, 55), sun, 175)
        pygame.draw.circle(glow, (255, 205, 80, 75), sun, 105)
        screen.blit(glow, (0, 0))
        pygame.draw.circle(screen, (240, 135, 30), sun, 66)
        for i in range(5):
            y = 260 + i * 95
            pygame.draw.line(screen, (120, 62, 18), (0, y), (rect.width, y + int(math.sin(t + i) * 14)), 2)

    elif theme_name == "cyan":
        for x in range(0, rect.width, 90):
            pygame.draw.line(screen, (18, 65, 92), (x, 0), (x, rect.height), 1)
        p = (int(rect.width * 0.22), int(rect.height * 0.68))
        pygame.draw.circle(screen, (35, 185, 215), p, 62)
        pygame.draw.circle(screen, (140, 245, 255), p, 62, 2)

    else:
        p1 = (int(rect.width * 0.17), int(rect.height * 0.24))
        pygame.draw.circle(screen, pal["planet1"], p1, 44)
        pygame.draw.circle(screen, pal["planet2"], (int(rect.width * 0.84), int(rect.height * 0.72)), 30)

    delay = 900 if theme_name == "violet" else 2300
    if now >= game._next_meteor_time and len(game._shooting_stars) < 4:
        sx = random.randint(int(rect.width * 0.15), rect.width)
        sy = random.randint(20, int(rect.height * 0.45))
        game._shooting_stars.append([float(sx), float(sy), -10.5, 5.6, 255])
        game._next_meteor_time = now + random.randint(delay, delay + 2200)

    alive = []
    for m in game._shooting_stars:
        m[0] += m[2]
        m[1] += m[3]
        m[4] -= 6
        if m[4] > 0 and m[1] < rect.height and m[0] > -120:
            end_pos = (int(m[0] - m[2] * 5.5), int(m[1] - m[3] * 5.5))
            pygame.draw.line(screen, pal["meteor"], (int(m[0]), int(m[1])), end_pos, 3)
            pygame.draw.circle(screen, (255, 255, 255), (int(m[0]), int(m[1])), 3)
            alive.append(m)
    game._shooting_stars = alive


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


def _init_blood_rain(screen_rect, count: int = 160):
    drops = []
    for _ in range(count):
        drops.append([
            random.randint(0, screen_rect.width),
            random.randint(-screen_rect.height, 0),
            random.randint(7, 16),
            random.randint(10, 24),
            random.choice([(200, 10, 25), (155, 0, 18), (235, 25, 40)]),
        ])
    return drops


def update_blood_rain(game):
    screen_rect = game.screen.get_rect()
    if not getattr(game, "blood_drops", None):
        game.blood_drops = _init_blood_rain(screen_rect)

    for drop in game.blood_drops:
        drop[1] += drop[2]
        if drop[1] > screen_rect.height:
            drop[0] = random.randint(0, screen_rect.width)
            drop[1] = random.randint(-120, -15)
            drop[2] = random.randint(7, 16)
            drop[3] = random.randint(10, 24)


def _draw_blood_rain_and_game_over(game):
    screen = game.screen
    rect = screen.get_rect()

    for x, y, _, length, color in getattr(game, "blood_drops", []):
        pygame.draw.line(screen, color, (x, y), (x, y + length), 3)

    overlay = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    overlay.fill((45, 0, 8, 115))
    screen.blit(overlay, (0, 0))

    font_big = pygame.font.SysFont(None, 112)
    font_sub = pygame.font.SysFont(None, 36)

    go_surf = font_big.render("GAME OVER", True, (255, 35, 55))
    screen.blit(go_surf, go_surf.get_rect(centerx=rect.centerx, centery=rect.centery - 45))

    stats = getattr(game, "stats", None)
    score_val = getattr(stats, "score", 0) if stats else 0
    sub_surf = font_sub.render(f"Score: {score_val}  |  R: Restart  |  B: Store", True, (245, 235, 235))
    screen.blit(sub_surf, sub_surf.get_rect(centerx=rect.centerx, top=rect.centery + 35))


def update_menu_background(game):
    ai_settings = game.settings
    screen = game.screen
    aliens = game.aliens
    alien_bullets = game.alien_bullets

    if not aliens:
        create_fleet(ai_settings, screen, game.ship, aliens, game.stats, None)

    for alien in aliens.sprites():
        if hasattr(alien, "check_edges") and alien.check_edges():
            ai_settings.fleet_direction *= -1
            break

    aliens.update()

    now = pygame.time.get_ticks()
    if aliens and now - getattr(game, "last_alien_shot_time", 0) >= 650:
        if len(alien_bullets) < 10:
            shooter = random.choice(aliens.sprites())
            alien_bullets.add(AlienBullet(game, shooter))
            game.last_alien_shot_time = now

    alien_bullets.update()
    screen_h = screen.get_rect().height
    for b in alien_bullets.copy():
        if b.rect.top >= screen_h:
            alien_bullets.remove(b)


def _draw_main_menu(game):
    screen = game.screen
    rect = screen.get_rect()

    dim = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    dim.fill((8, 12, 24, 110))
    screen.blit(dim, (0, 0))

    font_title = pygame.font.SysFont(None, 86)
    font_btn = pygame.font.SysFont(None, 38)
    font_sub = pygame.font.SysFont(None, 24)

    title = font_title.render("ALIEN INVASION", True, (245, 250, 255))
    screen.blit(title, title.get_rect(centerx=rect.centerx, centery=rect.centery - 155))

    play_rect = pygame.Rect(0, 0, 260, 64)
    play_rect.center = (rect.centerx, rect.centery - 30)
    pygame.draw.rect(screen, (30, 175, 95), play_rect, border_radius=10)
    pygame.draw.rect(screen, (220, 255, 235), play_rect, width=2, border_radius=10)
    play_txt = font_btn.render("PLAY", True, (255, 255, 255))
    screen.blit(play_txt, play_txt.get_rect(center=play_rect.center))

    inv_rect = pygame.Rect(0, 0, 260, 56)
    inv_rect.center = (rect.centerx, rect.centery + 52)
    pygame.draw.rect(screen, (35, 95, 165), inv_rect, border_radius=10)
    pygame.draw.rect(screen, (185, 225, 255), inv_rect, width=2, border_radius=10)
    inv_txt = font_btn.render("INVENTORY (I)", True, (255, 255, 255))
    screen.blit(inv_txt, inv_txt.get_rect(center=inv_rect.center))

    store_rect = pygame.Rect(0, 0, 260, 56)
    store_rect.center = (rect.centerx, rect.centery + 124)
    pygame.draw.rect(screen, (195, 135, 25), store_rect, border_radius=10)
    pygame.draw.rect(screen, (255, 235, 150), store_rect, width=2, border_radius=10)
    store_txt = font_btn.render("STORE (B)", True, (255, 255, 255))
    screen.blit(store_txt, store_txt.get_rect(center=store_rect.center))

    hint = font_sub.render("Coins: " + str(getattr(game.stats, "coins", 0)), True, (255, 220, 80))
    screen.blit(hint, hint.get_rect(centerx=rect.centerx, top=store_rect.bottom + 18))

    game.menu_buttons = {
        "play": play_rect,
        "inventory": inv_rect,
        "store": store_rect,
    }


def _start_new_game(game):
    ai_settings = game.settings
    stats = game.stats
    sb = getattr(game, "sb", None)

    if hasattr(ai_settings, "initialize_dynamic_settings"):
        ai_settings.initialize_dynamic_settings()
    stats.reset_stats()
    stats.game_active = True
    game.game_over = False
    game.blood_drops = []

    if hasattr(game, "store") and hasattr(game.store, "apply_to_settings"):
        game.store.apply_to_settings(ai_settings)
        stats.ships_left += game.store.equipped.get("hp", 0)

    pygame.mouse.set_visible(False)
    if sb is not None and hasattr(sb, "prep_images"):
        sb.prep_images()

    game.aliens.empty()
    game.bullets.empty()
    game.alien_bullets.empty()
    game.boss_group.empty()

    create_fleet(ai_settings, game.screen, game.ship, game.aliens, stats, game.boss_group)
    _center_ship(game.ship, game.screen)


def _draw_store_overlay(game, store, settings, stats):
    screen = game.screen
    rect = screen.get_rect()
    overlay = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    overlay.fill((10, 14, 26, 232))
    screen.blit(overlay, (0, 0))

    font_title = pygame.font.SysFont(None, 46)
    font_item = pygame.font.SysFont(None, 28)
    font_hint = pygame.font.SysFont(None, 24)

    items = list(getattr(settings, "store_items", {}).items()) if settings is not None else []
    per_page = 10
    total_pages = max(1, (len(items) + per_page - 1) // per_page)
    page = max(0, min(getattr(game, "store_page", 0), total_pages - 1))
    game.store_page = page

    title = font_title.render(f"STORE  (Page {page + 1}/{total_pages})", True, (255, 215, 0))
    screen.blit(title, title.get_rect(centerx=rect.centerx, top=48))

    coins_val = getattr(stats, "coins", 0) if stats is not None else 0
    coins_surf = font_item.render(f"Coins: {coins_val}  |  Total Items: {len(items)}", True, (255, 230, 90))
    screen.blit(coins_surf, coins_surf.get_rect(centerx=rect.centerx, top=96))

    owned = getattr(store, "owned_items", set()) if store is not None else set()
    page_items = items[page * per_page : (page + 1) * per_page]
    y = 148
    for idx, (item_id, data) in enumerate(page_items, start=1):
        key_label = "0" if idx == 10 else str(idx)
        is_owned = item_id in owned
        cost = data.get("cost", 0)
        status = "OWNED" if is_owned else f"{cost} Coins"
        label = f"[{key_label}] {data.get('name', item_id)}  -  {status}"
        if is_owned:
            color = (130, 220, 150)
        elif coins_val >= cost:
            color = (235, 240, 255)
        else:
            color = (140, 145, 160)
        surf = font_item.render(label, True, color)
        screen.blit(surf, surf.get_rect(centerx=rect.centerx, top=y))
        y += 42

    msg = getattr(game, "status_message", "")
    if msg:
        msg_surf = font_hint.render(msg, True, (180, 210, 255))
        screen.blit(msg_surf, msg_surf.get_rect(centerx=rect.centerx, bottom=rect.bottom - 90))

    hint = font_hint.render("1-0: Buy  |  Left/Right: Page  |  I: Inventory  |  B / ESC: Close", True, (210, 215, 225))
    screen.blit(hint, hint.get_rect(centerx=rect.centerx, bottom=rect.bottom - 50))


def _draw_inventory_overlay(game, store, settings, stats):
    screen = game.screen
    rect = screen.get_rect()
    overlay = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    overlay.fill((12, 16, 30, 232))
    screen.blit(overlay, (0, 0))

    font_title = pygame.font.SysFont(None, 46)
    font_item = pygame.font.SysFont(None, 28)
    font_hint = pygame.font.SysFont(None, 24)

    store_items = getattr(settings, "store_items", {}) if settings is not None else {}
    owned_ids = [item_id for item_id in store_items if item_id in getattr(store, "owned_items", set())]
    equipped_ids = getattr(store, "equipped_ids", {}) if store is not None else {}

    per_page = 10
    total_pages = max(1, (len(owned_ids) + per_page - 1) // per_page)
    page = max(0, min(getattr(game, "inventory_page", 0), total_pages - 1))
    game.inventory_page = page

    title = font_title.render(f"INVENTORY  (Page {page + 1}/{total_pages})", True, (120, 220, 255))
    screen.blit(title, title.get_rect(centerx=rect.centerx, top=48))

    if not owned_ids:
        empty_surf = font_item.render("Inventory is empty. Open Store (B) to buy.", True, (180, 185, 200))
        screen.blit(empty_surf, empty_surf.get_rect(centerx=rect.centerx, top=220))
    else:
        page_ids = owned_ids[page * per_page : (page + 1) * per_page]
        y = 148
        for idx, item_id in enumerate(page_ids, start=1):
            key_label = "0" if idx == 10 else str(idx)
            data = store_items[item_id]
            cat = data.get("category")
            is_eq = equipped_ids.get(cat) == item_id
            state = "EQUIPPED" if is_eq else ("Passive" if cat not in ("bg", "ship") else "Press key to equip")
            label = f"[{key_label}] {data.get('name', item_id)}  -  {state}"
            color = (255, 215, 0) if is_eq else (225, 235, 245)
            surf = font_item.render(label, True, color)
            screen.blit(surf, surf.get_rect(centerx=rect.centerx, top=y))
            y += 44

    msg = getattr(game, "status_message", "")
    if msg:
        msg_surf = font_hint.render(msg, True, (180, 210, 255))
        screen.blit(msg_surf, msg_surf.get_rect(centerx=rect.centerx, bottom=rect.bottom - 90))

    hint = font_hint.render("1-0: Equip/Unequip  |  Left/Right: Page  |  B: Store  |  I / ESC: Close", True, (210, 215, 225))
    screen.blit(hint, hint.get_rect(centerx=rect.centerx, bottom=rect.bottom - 50))


def _handle_store_keydown(event, game):
    store = getattr(game, "store", None)
    settings = getattr(game, "settings", None) or getattr(game, "ai_settings", None)
    stats = getattr(game, "stats", None)
    sb = getattr(game, "sb", None)

    if event.key in (pygame.K_ESCAPE, pygame.K_b):
        game.store_open = False
        if stats is not None:
            pygame.mouse.set_visible(not stats.game_active or getattr(game, "game_over", False))
        return
    if event.key == pygame.K_i:
        game.store_open = False
        game.inventory_open = True
        game.inventory_page = 0
        game.status_message = "1-0: Equip/Unequip | Left/Right: Page"
        return

    items = list(getattr(settings, "store_items", {}).items()) if settings is not None else []
    per_page = 10
    total_pages = max(1, (len(items) + per_page - 1) // per_page)

    if event.key == pygame.K_RIGHT:
        game.store_page = (getattr(game, "store_page", 0) + 1) % total_pages
        return
    if event.key == pygame.K_LEFT:
        game.store_page = (getattr(game, "store_page", 0) - 1) % total_pages
        return

    if store is None or settings is None or stats is None:
        return

    if event.key in _NUM_KEYS:
        idx = _NUM_KEYS.index(event.key)
        abs_idx = getattr(game, "store_page", 0) * per_page + idx
        if abs_idx < len(items):
            item_id, item_data = items[abs_idx]
            if not hasattr(settings, "base_bullet_damage"):
                settings.base_bullet_damage = getattr(settings, "bullet_damage", 1)
            if store.buy_item(item_id, item_data, stats, settings):
                game.status_message = f"Bought: {item_data.get('name', item_id)}"
                if sb is not None and hasattr(sb, "prep_images"):
                    sb.prep_images()
            else:
                game.status_message = "Not enough coins or already owned"


def _handle_inventory_keydown(event, game):
    store = getattr(game, "store", None)
    settings = getattr(game, "settings", None) or getattr(game, "ai_settings", None)
    stats = getattr(game, "stats", None)

    if event.key in (pygame.K_ESCAPE, pygame.K_i):
        game.inventory_open = False
        if stats is not None:
            pygame.mouse.set_visible(not stats.game_active or getattr(game, "game_over", False))
        return
    if event.key == pygame.K_b:
        game.inventory_open = False
        game.store_open = True
        game.store_page = 0
        game.status_message = "1-0: Buy | Left/Right: Page | I: Inventory | B / ESC: Close"
        return

    if store is None or settings is None:
        return

    store_items = getattr(settings, "store_items", {})
    owned_ids = [item_id for item_id in store_items if item_id in store.owned_items]
    per_page = 10
    total_pages = max(1, (len(owned_ids) + per_page - 1) // per_page)

    if event.key == pygame.K_RIGHT:
        game.inventory_page = (getattr(game, "inventory_page", 0) + 1) % total_pages
        return
    if event.key == pygame.K_LEFT:
        game.inventory_page = (getattr(game, "inventory_page", 0) - 1) % total_pages
        return

    if event.key in _NUM_KEYS:
        idx = _NUM_KEYS.index(event.key)
        abs_idx = getattr(game, "inventory_page", 0) * per_page + idx
        if abs_idx < len(owned_ids):
            item_id = owned_ids[abs_idx]
            if store.equip_item(item_id, store_items, settings):
                game.status_message = f"Updated: {store_items[item_id].get('name', item_id)}"
            else:
                game.status_message = "Item is passive"


def check_events(ai_settings, *rest):
    game = ai_settings if not rest else None
    if not rest:
        ai_settings, screen, stats, sb, play_button, ship, aliens, bullets = _unpack(ai_settings, ())
    else:
        screen, stats, sb, play_button, ship, aliens, bullets = rest

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if game is not None and getattr(game, "store_open", False):
                _handle_store_keydown(event, game)
                continue
            if game is not None and getattr(game, "inventory_open", False):
                _handle_inventory_keydown(event, game)
                continue

            if event.key == pygame.K_b and game is not None and hasattr(game, "store"):
                game.store_open = True
                game.inventory_open = False
                game.store_page = 0
                game.status_message = "1-0: Buy | Left/Right: Page | I: Inventory | B / ESC: Close"
                pygame.mouse.set_visible(True)
            elif event.key == pygame.K_i and game is not None and hasattr(game, "store"):
                game.inventory_open = True
                game.store_open = False
                game.inventory_page = 0
                game.status_message = "1-0: Equip/Unequip | Left/Right: Page"
                pygame.mouse.set_visible(True)
            elif event.key == pygame.K_r and game is not None and getattr(game, "game_over", False):
                _start_new_game(game)
            elif event.key == pygame.K_RIGHT:
                ship.moving_right = True
            elif event.key == pygame.K_LEFT:
                ship.moving_left = True
            elif event.key == pygame.K_SPACE and not (game is not None and getattr(game, "game_over", False)):
                if len(bullets) < getattr(ai_settings, "bullets_allowed", 5):
                    bullets.add(_create_bullet(ai_settings, screen, ship))
            elif event.key == pygame.K_q:
                pygame.quit()
                sys.exit()
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                ship.moving_right = False
            elif event.key == pygame.K_LEFT:
                ship.moving_left = False
        elif event.type == pygame.MOUSEBUTTONDOWN and game is not None:
            if getattr(game, "store_open", False) or getattr(game, "inventory_open", False) or getattr(game, "game_over", False):
                continue
            if not stats.game_active:
                mx, my = pygame.mouse.get_pos()
                btns = getattr(game, "menu_buttons", {})
                if "play" in btns and btns["play"].collidepoint(mx, my):
                    _start_new_game(game)
                elif "inventory" in btns and btns["inventory"].collidepoint(mx, my):
                    game.inventory_open = True
                    game.inventory_page = 0
                    game.status_message = "1-0: Equip/Unequip | Left/Right: Page"
                elif "store" in btns and btns["store"].collidepoint(mx, my):
                    game.store_open = True
                    game.store_page = 0
                    game.status_message = "1-0: Buy | Left/Right: Page | I: Inventory | B / ESC: Close"
                elif play_button is not None and play_button.rect.collidepoint(mx, my):
                    _start_new_game(game)


def create_fleet(ai_settings, screen, ship, aliens, stats=None, boss_group=None):
    ctx = _Ctx(ai_settings, screen, ship)
    level = getattr(stats, "level", 1) if stats is not None else 1

    if boss_group is not None:
        boss_group.empty()
        if level % 3 == 0:
            boss = Boss(ai_settings, screen, level)
            boss_group.add(boss)

    sample = Alien(ctx)
    aw, ah = sample.rect.width, sample.rect.height
    base_count = getattr(ai_settings, "alien_count_base", 12)
    target_count = max(6, min(18, base_count + (level - 1) * 2))
    jitter = getattr(ai_settings, "alien_spawn_jitter", 26)

    placed = []
    attempts = 0
    while len(placed) < target_count and attempts < target_count * 25:
        attempts += 1
        x = random.randint(20, max(21, ai_settings.screen_width - aw - 20))
        y = random.randint(65, max(120, int(ai_settings.screen_height * 0.42)))
        candidate = pygame.Rect(x, y, aw + jitter, ah + jitter)
        if any(candidate.colliderect(r) for r in placed):
            continue
        placed.append(candidate)

        alien = Alien(ctx)
        alien.x = float(x)
        alien.rect.x = x
        alien.rect.y = y
        aliens.add(alien)


def _ship_hit(game, ai_settings, screen, stats, sb, ship, aliens, bullets):
    if stats.ships_left > 0:
        stats.ships_left -= 1
        if sb is not None and hasattr(sb, "prep_images"):
            sb.prep_images()
        aliens.empty()
        bullets.empty()
        if hasattr(game, "alien_bullets"):
            game.alien_bullets.empty()
        boss_group = getattr(game, "boss_group", None)
        create_fleet(ai_settings, screen, ship, aliens, stats, boss_group)
        _center_ship(ship, screen)
        pygame.time.delay(450)
    else:
        stats.game_active = False
        game.game_over = True
        game.blood_drops = _init_blood_rain(screen.get_rect())
        pygame.mouse.set_visible(True)


def update_bullets(game):
    ai_settings = game.settings
    stats = game.stats
    sb = getattr(game, "sb", None)
    bullets = game.bullets
    aliens = game.aliens
    boss_group = getattr(game, "boss_group", None)

    bullets.update()
    for b in bullets.copy():
        if b.rect.bottom <= 0:
            bullets.remove(b)

    dmg = getattr(ai_settings, "bullet_damage", 1)
    level_mult = 1.0 + max(0, stats.level - 1) * 0.75

    collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
    if collisions:
        pts = getattr(ai_settings, "alien_points", 50)
        coins_per_kill = getattr(ai_settings, "alien_coins", 140)
        for hit in collisions.values():
            stats.score += pts * len(hit) * dmg
            stats.coins += int(len(hit) * coins_per_kill * level_mult)
        if stats.score > stats.high_score:
            stats.high_score = stats.score
        if sb is not None and hasattr(sb, "prep_images"):
            sb.prep_images()

    if boss_group is not None and len(boss_group) > 0:
        boss_hits = pygame.sprite.groupcollide(boss_group, bullets, False, True)
        for boss, hit_bullets in boss_hits.items():
            boss.hp -= len(hit_bullets) * dmg
            if boss.hp <= 0:
                boss.kill()
                boss_reward = int(getattr(ai_settings, "boss_coins", 1500) * (1.0 + (boss.level // 3) * 1.1))
                stats.score += getattr(ai_settings, "boss_points", 1200) * max(1, boss.level // 3)
                stats.coins += boss_reward
                if stats.score > stats.high_score:
                    stats.high_score = stats.score
                if sb is not None and hasattr(sb, "prep_images"):
                    sb.prep_images()

    boss_alive = boss_group is not None and len(boss_group) > 0
    if len(aliens) == 0 and not boss_alive:
        bullets.empty()
        if hasattr(game, "alien_bullets"):
            game.alien_bullets.empty()
        if hasattr(ai_settings, "increase_speed"):
            ai_settings.increase_speed()
        stats.level += 1
        if sb is not None and hasattr(sb, "prep_images"):
            sb.prep_images()
        create_fleet(ai_settings, game.screen, game.ship, aliens, stats, boss_group)


def update_aliens(game):
    ai_settings = game.settings
    screen = game.screen
    stats = game.stats
    sb = getattr(game, "sb", None)
    ship = game.ship
    aliens = game.aliens
    bullets = game.bullets

    for alien in aliens.sprites():
        if hasattr(alien, "check_edges") and alien.check_edges():
            drop = getattr(ai_settings, "fleet_drop_speed", 12)
            for a in aliens.sprites():
                a.rect.y += drop
            ai_settings.fleet_direction *= -1
            break

    aliens.update()

    now = pygame.time.get_ticks()
    delay = max(350, getattr(ai_settings, "alien_fire_delay", 950) - stats.level * 40)
    allowed = getattr(ai_settings, "alien_bullets_allowed", 6) + stats.level // 2
    if aliens and now - getattr(game, "last_alien_shot_time", 0) >= delay:
        if len(game.alien_bullets) < allowed:
            shooter = random.choice(aliens.sprites())
            game.alien_bullets.add(AlienBullet(game, shooter))
            game.last_alien_shot_time = now

    if pygame.sprite.spritecollideany(ship, aliens):
        _ship_hit(game, ai_settings, screen, stats, sb, ship, aliens, bullets)
        return

    bottom = screen.get_rect().bottom
    for alien in aliens.sprites():
        if alien.rect.bottom >= bottom:
            _ship_hit(game, ai_settings, screen, stats, sb, ship, aliens, bullets)
            break


def update_boss(game):
    boss_group = getattr(game, "boss_group", None)
    if not boss_group:
        return

    boss_group.update()
    now = pygame.time.get_ticks()

    for boss in boss_group.sprites():
        if now - boss.last_shot_time >= boss.fire_delay:
            boss.last_shot_time = now
            for offset in (-34, 0, 34):
                b = AlienBullet(game, boss)
                b.rect.centerx = boss.rect.centerx + offset
                b.rect.top = boss.rect.bottom - 6
                b.y = float(b.rect.y)
                game.alien_bullets.add(b)

        if pygame.sprite.collide_rect(game.ship, boss):
            _ship_hit(game, game.settings, game.screen, game.stats, game.sb, game.ship, game.aliens, game.bullets)
            return


def update_enemy_bullets(game):
    alien_bullets = getattr(game, "alien_bullets", None)
    if alien_bullets is None:
        return

    alien_bullets.update()
    screen_h = game.screen.get_rect().height
    for b in alien_bullets.copy():
        if b.rect.top >= screen_h:
            alien_bullets.remove(b)

    if pygame.sprite.spritecollideany(game.ship, alien_bullets):
        alien_bullets.empty()
        _ship_hit(game, game.settings, game.screen, game.stats, game.sb, game.ship, game.aliens, game.bullets)


def update_screen(ai_settings, *rest):
    game = ai_settings if not rest else None
    if not rest:
        ai_settings, screen, stats, sb, play_button, ship, aliens, bullets = _unpack(ai_settings, ())
    else:
        screen, stats, sb, ship, aliens, bullets, play_button = rest

    screen.fill(ai_settings.bg_color)
    if game is not None:
        _draw_space_background(game, ai_settings)
    for b in bullets.sprites():
        b.draw_bullet()
    if game is not None and getattr(game, "alien_bullets", None):
        for eb in game.alien_bullets.sprites():
            eb.draw_bullet()
    if stats.game_active or getattr(game, "game_over", False):
        ship.blitme()
    aliens.draw(screen)
    if game is not None and getattr(game, "boss_group", None):
        for boss in game.boss_group.sprites():
            boss.draw()
    if sb is not None:
        sb.show_score()
    if not stats.game_active and not getattr(game, "game_over", False) and game is not None:
        _draw_main_menu(game)
    if game is not None and getattr(game, "game_over", False):
        _draw_blood_rain_and_game_over(game)
    if game is not None and getattr(game, "store_open", False):
        _draw_store_overlay(game, getattr(game, "store", None), ai_settings, stats)
    elif game is not None and getattr(game, "inventory_open", False):
        _draw_inventory_overlay(game, getattr(game, "store", None), ai_settings, stats)
    pygame.display.flip()

class StoreInventory:
    def __init__(self) -> None:
        self.owned_items = set()
        self.equipped_ids = {
            "bg": None,
            "ship": None,
        }
        self.equipped_images = {
            "ship": None,
        }
        self.equipped_themes = {
            "bg": "default",
        }
        self.equipped = {
            "bg": None,
            "ship": None,
            "damage": 0,
            "hp": 0,
            "ammo": 0,
            "speed": 0.0,
        }

    def can_buy(self, item_id: str, item_data: dict, coins: int) -> bool:
        if item_id in self.owned_items:
            return False
        return coins >= item_data.get("cost", 0)

    def buy_item(self, item_id: str, item_data: dict, stats, settings) -> bool:
        cost = item_data.get("cost", 0)
        if item_id in self.owned_items or stats.coins < cost:
            return False

        stats.coins -= cost
        self.owned_items.add(item_id)

        category = item_data.get("category")
        value = item_data.get("value")

        if category in ("bg", "ship"):
            self.equipped_ids[category] = item_id
            self.equipped[category] = value
            if category == "ship":
                self.equipped_images["ship"] = item_data.get("image")
            elif category == "bg":
                self.equipped_themes["bg"] = item_data.get("theme", "default")
        elif category == "damage":
            self.equipped["damage"] = max(self.equipped["damage"], int(value or 0))
        elif category == "hp":
            old_hp = self.equipped["hp"]
            new_hp = max(old_hp, int(value or 0))
            self.equipped["hp"] = new_hp
            stats.ships_left += max(0, new_hp - old_hp)
        elif category == "ammo":
            self.equipped["ammo"] = max(self.equipped["ammo"], int(value or 0))
        elif category == "speed":
            self.equipped["speed"] = max(self.equipped["speed"], float(value or 0.0))

        self.apply_to_settings(settings)
        return True

    def equip_item(self, item_id: str, store_items: dict, settings) -> bool:
        if item_id not in self.owned_items or item_id not in store_items:
            return False
        item_data = store_items[item_id]
        category = item_data.get("category")
        if category not in ("bg", "ship"):
            return False

        if self.equipped_ids.get(category) == item_id:
            self.equipped_ids[category] = None
            self.equipped[category] = None
            if category == "bg":
                self.equipped_themes["bg"] = "default"
                settings.bg_color = (15, 18, 35)
                settings.bg_theme = "default"
            elif category == "ship":
                self.equipped_images["ship"] = None
                settings.ship_color = None
                settings.ship_image = None
        else:
            self.equipped_ids[category] = item_id
            self.equipped[category] = item_data.get("value")
            if category == "ship":
                self.equipped_images["ship"] = item_data.get("image")
            elif category == "bg":
                self.equipped_themes["bg"] = item_data.get("theme", "default")
            self.apply_to_settings(settings)
        return True

    def apply_to_settings(self, settings) -> None:
        if self.equipped["bg"] is not None:
            settings.bg_color = self.equipped["bg"]
        settings.bg_theme = self.equipped_themes.get("bg", "default")
        if self.equipped["ship"] is not None:
            settings.ship_color = self.equipped["ship"]
        settings.ship_image = self.equipped_images.get("ship")

        base_dmg = getattr(settings, "base_bullet_damage", 1)
        settings.bullet_damage = base_dmg + self.equipped["damage"]

        base_ammo = getattr(settings, "base_bullets_allowed", 5)
        settings.bullets_allowed = base_ammo + self.equipped["ammo"]

        base_spd = getattr(settings, "base_ship_speed_factor", 5.5)
        settings.ship_speed_factor = base_spd + self.equipped["speed"]

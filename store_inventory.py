class StoreInventory:
    def __init__(self) -> None:
        self.owned_items = set()
        self.equipped = {
            "bg": None,
            "ship": None,
            "damage": 0,
            "hp": 0,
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
            self.equipped[category] = value
        elif category == "damage":
            self.equipped["damage"] += int(value or 0)
        elif category == "hp":
            self.equipped["hp"] += int(value or 0)
            stats.ships_left += int(value or 0)

        self.apply_to_settings(settings)
        return True

    def apply_to_settings(self, settings) -> None:
        if self.equipped["bg"] is not None:
            settings.bg_color = self.equipped["bg"]
        if self.equipped["ship"] is not None:
            settings.ship_color = self.equipped["ship"]
        base_dmg = getattr(settings, "base_bullet_damage", 1)
        settings.bullet_damage = base_dmg + self.equipped["damage"]

"""LootGen — симулятор выпадения лута из сундуков."""

import random
from rich.console import Console
from rich.table import Table

console = Console()

LOOT_TABLE = [
    {"name": "Обычный меч", "rarity": "Common", "weight": 50},
    {"name": "Зелье здоровья", "rarity": "Common", "weight": 30},
    {"name": "Серебряный щит", "rarity": "Uncommon", "weight": 15},
    {"name": "Огненный посох", "rarity": "Rare", "weight": 4},
    {"name": "Легендарный артефакт", "rarity": "Legendary", "weight": 1},
]

RARITY_COLORS = {
    "Common": "white",
    "Uncommon": "green",
    "Rare": "blue",
    "Legendary": "yellow",
}


def roll_loot():
    """Выбирает предмет из таблицы лута на основе весов."""
    population = [item["name"] for item in LOOT_TABLE]
    weights = [item["weight"] for item in LOOT_TABLE]
    return random.choices(population, weights=weights, k=1)[0]


def get_item_by_name(name):
    """Возвращает данные предмета по имени."""
    for item in LOOT_TABLE:
        if item["name"] == name:
            return item
    return None


def simulate(rolls=10):
    """Симулирует открытие сундуков и выводит результаты."""
    results = {}
    for _ in range(rolls):
        item_name = roll_loot()
        results[item_name] = results.get(item_name, 0) + 1

    table = Table(title=f"Результаты симуляции ({rolls} сундуков)")
    table.add_column("Предмет", style="cyan")
    table.add_column("Редкость")
    table.add_column("Выпало", justify="right")
    table.add_column("Шанс (теор.)", justify="right")

    total_weight = sum(item["weight"] for item in LOOT_TABLE)

    for item in LOOT_TABLE:
        count = results.get(item["name"], 0)
        theoretical = f"{item['weight'] / total_weight * 100:.1f}%"
        color = RARITY_COLORS.get(item["rarity"], "white")
        table.add_row(
            item["name"],
            f"[{color}]{item['rarity']}[/{color}]",
            str(count),
            theoretical,
        )

    console.print(table)


if __name__ == "__main__":
    console.print("[bold magenta]LootGen v1.0 — Симулятор лута[/bold magenta]")
    simulate(rolls=100)

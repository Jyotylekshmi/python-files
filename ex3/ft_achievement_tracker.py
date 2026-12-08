import random


ACHIEVEMENT_CATALOG = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Puzzle Master",
    "Perfect Run",
    "Dragon Slayer",
    "Hidden Path",
    "Time Bender",
    "Legendary Hero",
    "Arena Champion",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(1, len(ACHIEVEMENT_CATALOG))
    selected = random.sample(ACHIEVEMENT_CATALOG, count)
    return set(selected)


def ft_achievement_tracker() -> None:
    print("=== Achievement Tracker System ===\n")

    player_names = ["Alice", "Bob", "Charlie", "Dylan"]
    players: list[tuple[str, set[str]]] = []

    for name in player_names:
        achievements = gen_player_achievements()
        players.append((name, achievements))
        print(f"Player {name}: {achievements}")

    catalog = set(ACHIEVEMENT_CATALOG)
    print(f"\nAll distinct achievements: {catalog}\n")

    common = set.intersection(*(achievements for _, achievements in players))
    print(f"Common achievements: {common}\n")

    for name, achievements in players:
        missing = catalog.difference(achievements)
        print(f"{name} is missing: {missing}")
    print("\n")

    for name, achievements in players:
        other_achievements = set()
        for other_name, other_set in players:
            if other_name != name:
                other_achievements.update(other_set)

        unique = achievements.difference(other_achievements)
        print(f"Only {name} has: {unique}")


if __name__ == "__main__":
    ft_achievement_tracker()

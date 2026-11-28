from character import create_hero
hero_stats = {
    "hp": 100,
    "attack": 20,
    "defense": 10,
    "level": 1
}
hero = create_hero("Arian", hero_stats)
Sofira_stats = {
    "hp": 115,
    "attack": 30,
    "defense": 15,
    "level": 1
}
print("Dungeon Code")
print("Героя створено!")
print("Ім'я:", hero["name"])
print("Здоров'я:", hero["hp"])
print("Атака:", hero["attack"])
print("Захист:", hero["defense"])
print("Рівень:", hero["level"])
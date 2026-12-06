from character import create_hero

hero_stats = {
    "hp": 100,
    "attack": 20,
    "defense": 10,
    "level": 1
}

from character import create_mag

mag_stats = {
    "hp": 100,
    "attack": 20,
    "defense": 10,
    "level": 1
}

from character import create_mag

hero = create_hero("Lily", hero_stats)
Lily_stats = {
    "hp": 100,
    "attack": 50,
    "defense": 20,
    "level": 1
}
hero = create_hero("Lily", hero_stats)
Bob_stats = {
    "hp": 115,
    "attack": 20,
    "defense": 15,
    "level": 1
}
mag = create_mag("Bob", Bob_stats)

print("Dungeon Code")
print("Мага створено!")
print("Ім'я:", mag["name"])
print("Здоров'я:", mag["hp"])
print("Атака:", mag["attack"])
print("Захист:", mag["defense"])
print("Рівень:", mag["level"])
print("Героя створено!")
print("Ім'я:", hero["name"])
print("Здоров'я:", hero["hp"])
print("Атака:", hero["attack"])
print("Захист:", hero["defense"])
print("Рівень:", hero["level"])
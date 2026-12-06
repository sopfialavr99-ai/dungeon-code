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

aria_stats = {
    "hp": 90,
    "attack": 35,
    "defense": 15,
    "level": 1
}

aria = create_hero("Aria", aria_stats)

drako_stats = {
    "hp": 150,
    "attack": 30,
    "defense": 40,
    "level": 1
}

drako = create_hero("Drako", drako_stats)


print("Dungeon Code")
print("Мага створено!")
print("Ім'я:", mag["name"])
print("Здоров'я:", mag["hp"])
print("Атака:", mag["attack"])
print("Захист:", mag["defense"])
print("Рівень:", mag["level"])
print("Першого героя створено!")
print("Ім'я:", hero["name"])
print("Здоров'я:", hero["hp"])
print("Атака:", hero["attack"])
print("Захист:", hero["defense"])
print("Рівень:", hero["level"])
print("Другого героя створено!")
print("Ім'я:", aria["name"])
print("Здоров'я:", aria["hp"])
print("Атака:", aria["attack"])
print("Захист:", aria["defense"])
print("Рівень:",aria["level"])
print("Третього героя створено!")
print("Ім'я:", drako["name"])
print("Здоров'я:", drako["hp"])
print("Атака:", drako["attack"])
print("Захист:", drako["defense"])
print("Рівень:", drako["level"])
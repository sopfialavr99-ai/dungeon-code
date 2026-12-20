
from inventory import Inventory
from inventory import Weapon, Potion
from character import create_hero
from character import create_mag
from character import Hero, Enemy

hero_stats = {
    "hp": 100,
    "attack": 20,
    "defense": 10,
    "level": 1
}

mag_stats = {
    "hp": 100,
    "attack": 20,
    "defense": 10,
    "level": 1
}

hero = create_hero("Lily", hero_stats)

Lily_stats = {
    "hp": 100,
    "attack": 50,
    "defense": 20,
    "level": 1
}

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
print("Рівень:", aria["level"])

print("Третього героя створено!")
print("Ім'я:", drako["name"])
print("Здоров'я:", drako["hp"])
print("Атака:", drako["attack"])
print("Захист:", drako["defense"])
print("Рівень:", drako["level"])

hero = Hero("Arin", 100, 20)
enemy = Enemy("Goblin", 60, 10)

inventory = Inventory()

print("\n=== ГЕРОЙ ===")
hero.show_role()
print(f"HP: {hero.hp}/{hero.max_hp}; атака: {hero.attack}")

print("\n=== ВИКОРИСТОВУЄМО МЕЧ ===")
hero.attack += 5
print(f"{hero.name} отримав +5 до атаки")
print(f"Нова сила атаки: {hero.attack}")

print("\n=== БИТВА ===")

while hero.is_alive() and enemy.is_alive():
    hero.attack_target(enemy)
    print(f"{enemy.name} отримав шкоду: {hero.attack}. HP: {enemy.hp}")

    if enemy.is_alive():
        enemy.attack_target(hero)
        print(f"{hero.name} отримав шкоду: {enemy.attack}. HP: {hero.hp}")

if hero.is_alive():
    print("Перемога!")
else:
    print("Поразка!")

sword = Weapon("Меч", 25)
bow = Weapon("Лук", 15)
potion = Potion("Зілля здоров'я", 50)

inventory.add_item(sword)
inventory.add_item(bow)
inventory.add_item(potion)

print("\n=== ІНВЕНТАР ===")
inventory.show_items()

print("\n=== НАЗВИ ПРЕДМЕТІВ ===")
print(inventory.get_item_names())

print("\n=== ПРЕДМЕТИ З МЕТОДОМ USE ===")
print([item.name for item in inventory.get_items_with_use()])
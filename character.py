def create_hero(name, stats):
    hero = {
        "name": name,
        "hp": stats["hp"],
        "attack": stats["attack"],
        "defense": stats["defense"],
        "level": stats["level"]
    }
    return hero


def create_mag(name, stats):
    mag = {
        "name": name,
        "hp": stats["hp"],
        "attack": stats["attack"],
        "defense": stats["defense"],
        "level": stats["level"]
    }
    return mag


class Character:
    def __init__(self, name, hp, attack):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack = attack

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        damage = max(0, damage)
        self.hp = max(0, self.hp - damage)

    def attack_target(self, target):
        print(f"{self.name} атакує {target.name}")
        target.take_damage(self.attack)

    def show_role(self):
        print(f"{self.name} - персонаж гри")


class Hero(Character):
    def show_role(self):
        print(f"{self.name} - герой гравця")
class Enemy(Character):
    def show_role(self):
        print(f"{self.name} - ворог")

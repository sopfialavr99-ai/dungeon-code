class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_items(self):
        for item in self.items:
            print(item.name)

    def get_item_names(self):
        return list(map(lambda item: item.name, self.items))

    def get_items_with_use(self):
        return list(filter(lambda item: hasattr(item, "use"), self.items))


class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def use(self):
        print(f"{self.name} завдає {self.damage} шкоди!")


class Potion:
    def __init__(self, name, healing):
        self.name = name
        self.healing = healing

    def use(self):
        print(f"{self.name} відновлює {self.healing} здоров'я!")
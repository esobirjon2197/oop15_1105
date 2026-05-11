class Animal:
    kingdom = "Animals"
    planet = "Earth"

    def __init__(self, name, color, weight, age):
        self.name = name
        self.color = color
        self.weight = weight
        self.age = age

    def show_animal(self):
        print(self.name, self.weight)

    def change_weight(self, new_weight):
        self.weight = new_weight


a1 = Animal("Sher", "sariq", 200, 5)
a1.show_animal()

print("-----")

a1.change_weight(220)
a1.show_animal()

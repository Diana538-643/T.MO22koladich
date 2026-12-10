class Animal:
    def __init__(self, name):
        self.name = name


    def speak(self):
        return "Общее действие"

class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color


    def speak(self):
        return "Мяу"

class Dog(Animal):
    def speak(self):
        return "Гав"

first = Cat("Мурка 3", "рыжая")
second = Dog("Бобик 3")
print(first.name, first.speak())
print(second.name, second.speak())
print(first.color)

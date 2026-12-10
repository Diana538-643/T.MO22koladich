class Student:
    def __init__(self, name, points):
        self.name = name
        self.points = points
        pass

    def add_points(self, amount):
        self.points += amount
        return self.points

a = Student('Анна', 15)
b = Student('Иван', 12)


print(a.name, a.points)
print(b.name, b.points)
print(a.add_points(3))
print(a.points, b.points)
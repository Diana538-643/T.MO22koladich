# Задание 1
print('\n# Задание 1')
x = 21


def show():
    x = 11
    print(x)

show()
print(x)

# В функции show() используется локальная переменная x = 11 которая создаётся в момент вызова функции.
# Локальная переменная никак не влияет на глобальную, обьявленную до функции, и может быть использована только в пределах той функции, в которой объявлена


#Задание 2
print('\n#Задание 2 ')
def total(*args):
    return sum(args)
print(total(11, 12, 13))


# Задание 3
print('\n# Задание 3')
def person(**kwargs):
    name = kwargs.get("name", "Гость")
    age = kwargs.get("age", 0)
    return name, age

print(person(name = "Нина", age = 17))

#Задание 4
print('\n#Задание 4')
def increase(x):
    return x + 1  # Число из варианта

def apply(func, value):
    return func(value)

print(apply(increase, 4))

# Задание 5
print("\n# Задание 5")
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)

countdown(4)

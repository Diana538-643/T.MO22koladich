def announce(func):
    def wrapper():
        result = func()
        print('Начинаем')
        return result
    return wrapper

@announce
def hello():
    print('Привет!')

hello()
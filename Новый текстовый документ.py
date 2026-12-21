# hello_sum.py

def greet(name: str) -> str:
    return f"Привет, {name}! Добро пожаловать в проект на GitHub."

def sum_numbers(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    user_name = "Разработчик"
    print(greet(user_name))

    x, y = 15, 27
    total = sum_numbers(x, y)
    print(f"Сумма {x} и {y} равна: {total}")

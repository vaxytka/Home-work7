result = []


def divider(a, b):
    if a < b:
        raise ValueError
    if b > 100:
        raise IndexError
    return a / b

try:
    data = {10: 2, 2: 5, "123": 4, 18: 0, []: 15, 8: 4}
except Exception as e:
    print(f"Помилка створення словника: {type(e).__name__} - {e}")
    data = {10: 2, 2: 5, "123": 4, 18: 0, 8: 4}

for key in data:
    try:
        res = divider(key, data[key])
        result.append(res)
    except Exception as e:
        print(f"Зловлено виняток: {type(e).__name__} (для key={key})")

print("Результат роботи:", result)

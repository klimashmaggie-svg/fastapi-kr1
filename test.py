import requests
import json

# Тестируем калькулятор
response = requests.post(
    'http://127.0.0.1:8000/calculate',
    json={"num1": 15, "num2": 7}
)
print("Калькулятор:", response.json())

# Тестируем пользователя
response = requests.get('http://127.0.0.1:8000/users')
print("Пользователь:", response.json())

# Тестируем проверку возраста
response = requests.post(
    'http://127.0.0.1:8000/user',
    json={"name": "Иван", "age": 25}
)
print("Проверка возраста:", response.json())

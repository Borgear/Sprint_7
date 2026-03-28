import random
import string

class DataGenerator:
    @staticmethod
    def generate_random_string(length): # Вспомогательный метод: создает строку из случайных латинских букв заданной длины.
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))

    @staticmethod
    def create_courier_payload(): # Генерирует случайные учетные данные (логин, пароль, имя) для создания курьера.
        return {
            "login": DataGenerator.generate_random_string(10),
            "password": DataGenerator.generate_random_string(10),
            "firstName": DataGenerator.generate_random_string(10)
        }
    @staticmethod
    def get_order_payload(colors=None): # Генерирует данные для заказа самоката. 
        return {
            "firstName": "Алекc",
            "lastName": "Тринадцатый",
            "address": "Подземстрой-2",
            "metroStation": 13,
            "phone": "+79998881313",
            "rentTime": 3,
            "deliveryDate": "2026-06-06",
            "comment": "Потом. Всё потом.",
            "color": colors
        }

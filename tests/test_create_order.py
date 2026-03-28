import pytest
import allure
from api_objects import OrderApi
from helpers import DataGenerator

class TestCreateOrder:
    api = OrderApi()

    @allure.title("Создание заказа с различными вариантами цветов")
    @pytest.mark.parametrize("colors", [
        ["BLACK"],           # Черный
        ["GREY"],            # Серый
        ["BLACK", "GREY"],   # Оба цвета
        []                   # Без указания цвета
    ])
    def test_create_order_with_various_colors(self, colors): # Проверяем, что заказ успешно создается при любой комбинации цветов.
        payload = DataGenerator.get_order_payload(colors)
        response = self.api.create_order(payload)
        assert response.status_code == 201
        assert "track" in response.json()

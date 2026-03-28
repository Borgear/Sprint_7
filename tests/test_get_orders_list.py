import allure
from api_objects import OrderApi

class TestGetOrdersList:
    api = OrderApi()

    @allure.title("Проверка получения списка заказов")
    def test_get_orders_list_success(self): # Проверяем, что API возвращает непустой список заказов.
        response = self.api.get_orders_list()
        assert response.status_code == 200
        orders = response.json().get("orders")
        assert isinstance(orders, list), "В ответе должен прийти список заказов"
        assert len(orders) > 0, "Список заказов пуст"

import requests
import allure
from urls import Urls

class CourierApi:
    @allure.step("API: Создать курьера")
    def create_courier(self, payload):
        return requests.post(f"{Urls.BASE_URL}{Urls.COURIER_CREATE}", json=payload)

    @allure.step("API: Логин курьера")
    def login_courier(self, login, password):
        payload = {"login": login, "password": password}
        return requests.post(f"{Urls.BASE_URL}{Urls.COURIER_LOGIN}", json=payload)

    @allure.step("API: Удалить курьера")
    def delete_courier(self, courier_id):
        return requests.delete(f"{Urls.BASE_URL}{Urls.COURIER_DELETE}{courier_id}")

class OrderApi:
    @allure.step("API: Создать заказ")
    def create_order(self, payload):
        return requests.post(f"{Urls.BASE_URL}{Urls.ORDERS}", json=payload)

    @allure.step("API: Получить список заказов")
    def get_orders_list(self):
        return requests.get(f"{Urls.BASE_URL}{Urls.ORDERS}")
   
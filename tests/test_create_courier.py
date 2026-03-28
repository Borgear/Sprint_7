import pytest
import allure
from api_objects import CourierApi
from helpers import DataGenerator

class TestCreateCourier:
    api = CourierApi()

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, courier_setup): # Проверка: можно создать нового курьера с валидными данными.
        payload = DataGenerator.create_courier_payload()
        response = self.api.create_courier(payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        login_resp = self.api.login_courier(payload["login"], payload["password"])
        self.api.delete_courier(login_resp.json()["id"])

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_fail(self): # Проверка: система не позволяет создать полный дубликат курьера.
        payload = DataGenerator.create_courier_payload()
        self.api.create_courier(payload)
        response = self.api.create_courier(payload)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Ошибка при создании курьера с уже существующим логином")
    def test_create_courier_existing_login_fail(self): # Проверка: нельзя занять уже существующий в системе логин.
        payload_1 = DataGenerator.create_courier_payload()
        payload_2 = DataGenerator.create_courier_payload()
        payload_2["login"] = payload_1["login"]
        self.api.create_courier(payload_1)
        response = self.api.create_courier(payload_2)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Ошибка при отсутствии обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_field_fail(self, missing_field): # Проверка: запрос отклоняется, если отсутствует логин или пароль.
        payload = DataGenerator.create_courier_payload()
        del payload[missing_field] 
        response = self.api.create_courier(payload)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

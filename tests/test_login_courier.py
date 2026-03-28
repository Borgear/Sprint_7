import pytest
import allure
from api_objects import CourierApi

class TestLoginCourier:
    api = CourierApi()

    @allure.title("Успешная авторизация курьера")
    def test_login_success(self, courier_setup): # Проверяем, что существующий курьер может войти в систему.
        login = courier_setup["payload"]["login"]
        password = courier_setup["payload"]["password"]
        response = self.api.login_courier(login, password)
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Ошибка авторизации: неверный логин или пароль")
    @pytest.mark.parametrize("login_key, password_key", [
        ("wrong", "valid"), # Неверный логин
        ("valid", "wrong"), # Неверный пароль
    ])
    def test_login_with_incorrect_credentials_fail(self, courier_setup, login_key, password_key): # Проверяем, что API возвращает 404 при ошибке в паре логин/пароль.
        credentials_map = {
            "valid": {
                "login": courier_setup["payload"]["login"],
                "password": courier_setup["payload"]["password"]
            },
            "wrong": {
                "login": "non_existent_user_777",
                "password": "incorrect_password_999"
            }
        }
        login = credentials_map[login_key]["login"]
        password = credentials_map[password_key]["password"]
        response = self.api.login_courier(login, password)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка авторизации: отсутствие обязательного поля")
    @pytest.mark.parametrize("field_to_empty", ["login", "password"])
    def test_login_missing_field_fail(self, courier_setup, field_to_empty): # Проверяем, что нельзя войти, если одно из полей (логин или пароль) пустое.
        data = {
            "login": courier_setup["payload"]["login"],
            "password": courier_setup["payload"]["password"]
        }
        data[field_to_empty] = "" 
        response = self.api.login_courier(data["login"], data["password"])
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка авторизации: несуществующий пользователь")
    def test_login_non_existent_user_fail(self): # Проверяем попытку входа под полностью вымышленными данными.
        response = self.api.login_courier("Alex_13", "no_pass_13")
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

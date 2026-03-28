import pytest
from helpers import DataGenerator 
from api_objects import CourierApi

@pytest.fixture
def courier_setup(): #Фикстура для автоматизации жизненного цикла курьера в тестах.
    api = CourierApi()
    payload = DataGenerator.create_courier_payload()
    api.create_courier(payload)
    login_response = api.login_courier(payload["login"], payload["password"])
    courier_id = login_response.json().get("id")
    yield {"payload": payload, "id": courier_id}
    if courier_id:
        api.delete_courier(courier_id)

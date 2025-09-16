import allure
import requests
import pytest
from helpers import urls


class TestCreateOrder:
    
    @allure.title("Создание заказа - параметризация по цветам")
    @pytest.mark.parametrize("color", [(["BLACK"]), (["GRAY"]), (["BLACK", "GRAY"]),([])])
    def test_create_order(self,color):
        payload = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2020-06-06",
        "comment": "Saske, come back to Konoha",
        'color' : color
        } 
        response = requests.post(urls.URL_orders,json=payload)
        assert response.status_code == 201
        assert "track" in response.json(), "В ответе нет track"

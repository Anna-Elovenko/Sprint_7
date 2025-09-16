import allure
import requests
from helpers import urls


class TestListOrders:
    
    @allure.title("Получение списка заказов")
    def test_get_list_orders(self):
        with allure.step("Отправляем GET запрос на /orders"):
            response = requests.get(urls.URL_orders)
        with allure.step("Проверяем код ответа и структуру списка"):
            assert response.status_code == 200
            assert "orders" in response.json()
            assert isinstance(response.json()["orders"], list)
        
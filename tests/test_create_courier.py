import allure
from helpers.courier_action import create_courier, delete_courier
from helpers import urls
import requests
import pytest

class TestCreateCourier:
    
    def setup_method(self):
        with allure.step("Создаём уникального курьера перед тестом"):
            self.courier = create_courier()

    def teardown_method(self):
        with allure.step("Удаляем курьера после теста"):
            delete_courier(self.courier["login"], self.courier["password"])
    
    @allure.title("Проверяем, что курьер успешно создан")
    def test_courier_create_success(self):
        assert self.courier["login"] != ""
        assert self.courier["password"] != ""
        assert self.courier["firstName"] != ""
    
    
    @allure.title("Создание двух одинаковых курьеров")
    def test_create_two_same_couriers(self):
        with allure.step("Отправляем запрос на создание курьера с существующими данными"):
            payload = {"login": self.courier["login"], 
                       "password": self.courier["password"], 
                       "firstName": self.courier["firstName"]}
            response = requests.post(urls.URL_courier, json=payload)
        with allure.step("Проверяем код ответа и сообщение об ошибке"):
            assert response.status_code == 409
            assert "Этот логин уже используется" in response.text
        
        
    @allure.title("Ошибка при отсутствии обязательных полей")    
    @pytest.mark.parametrize("payload", [
    ({"password": "validPassword123", "firstName": "ValidName"}),
    ({"login": "validLogin123", "firstName": "ValidName"})
    ])
    def test_create_courier_missing_fields(self, payload):
        response = requests.post(urls.URL_courier, json=payload)
        assert response.status_code == 400, "Ожидали 400"
        assert "Недостаточно данных" in response.text
        
        
    @allure.title("Ошибка создания курьера с уже существующим логином")    
    def test_courier_already_exists(self):
        with allure.step("Отправляем запрос на создание курьера с существующим логином"):
            payload = {"login": self.courier["login"], 
                       "password": "TestPassword567", 
                       "firstName": "Test"}
            response = requests.post(urls.URL_courier, json=payload)
        with allure.step("Проверяем код ответа и сообщение об ошибке"):
            assert response.status_code == 409
            assert "Этот логин уже используется" in response.text

import allure
from helpers import urls
import requests
from helpers.courier_action import create_courier, delete_courier

class TestLoginCourier:
    
    def setup_method(self):
        with allure.step("Создаём уникального курьера перед тестом"):
            self.courier = create_courier()

    def teardown_method(self):
        with allure.step("Удаляем курьера после теста"):
            delete_courier(self.courier["login"], self.courier["password"])
    
    
    @allure.title("Курьер может авторизоваться - успешный запрос возвращает id")
    def test_courier_can_login(self):
        login_payload = {"login": self.courier["login"], "password": self.courier["password"]}
        response = requests.post(urls.URL_login, json=login_payload)
        assert response.status_code == 200
        assert "id" in response.json()
        

    @allure.title("Ошибка при отсутствии обязательного поля при логине")
    def test_login_missing_fields_returns_error(self):
        payload = {
            "password": self.courier["password"]
        }
        response = requests.post(urls.URL_login, json=payload)
        assert response.status_code == 400
        assert response.json().get("message") == "Недостаточно данных для входа"
        
        
    @allure.title("Ошибка при неправильном пароле")    
    def test_login_with_wrong_password(self):
        wrong_payload = {"login": self.courier["login"], "password": "wrong_pass"}
        response = requests.post(urls.URL_login, json=wrong_payload)
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"
    
    
    @allure.title("Попытка входа несуществующим пользователем")    
    def test_login_nonexistent_user(self):
        payload = {
            "login": "nonexistent_login_123456",
            "password": "somePassword"
        }
        response = requests.post(urls.URL_login, json=payload)
        assert response.status_code == 404
        assert response.json().get("message") == "Учетная запись не найдена"

import requests
from helpers.generate_new_user import register_new_courier_and_return_login_password

BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

def create_courier():
    login, password, first_name = register_new_courier_and_return_login_password()
    return {"login": login, "password": password, "firstName": first_name}

def get_courier_id(login, password):
    response = requests.post(f"{BASE_URL}/courier/login", data={"login": login, "password": password})
    if response.status_code == 200 and "id" in response.json():
        return response.json()["id"]
    return None

def delete_courier(login, password):
    courier_id = get_courier_id(login, password)
    if courier_id:
        return requests.delete(f"{BASE_URL}/courier/{courier_id}").status_code
    return None

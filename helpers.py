import string
import random
import json
import requests
import allure
from datetime import datetime, timedelta
from constants import BASE_URL, ENDPOINTS


class DataGenerator:
    @staticmethod
    def generate_random_string(length=10):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))

    @staticmethod
    def generate_courier_data():
        return {
            "login": DataGenerator.generate_random_string(10),
            "password": DataGenerator.generate_random_string(10),
            "firstName": DataGenerator.generate_random_string(10)
        }

    @staticmethod
    def generate_order_data():
        return {
            "firstName": "Иван",
            "lastName": "Иванов",
            "address": "ул. Пушкина, 10",
            "metroStation": random.randint(1, 10),
            "phone": f"+7{random.randint(9000000000, 9999999999)}",
            "rentTime": random.randint(1, 7),
            "deliveryDate": (datetime.now() + timedelta(days=random.randint(1, 30))).strftime("%Y-%m-%d"),
            "comment": "тестовый заказ"
        }


class ApiClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.endpoints = ENDPOINTS
    
    @allure.step("Создание курьера")
    def create_courier(self, courier_data):
        response = requests.post(
            f'{self.base_url}{self.endpoints["courier"]}',
            data=courier_data
        )
        return response

    @allure.step("Авторизация курьера")
    def login_courier(self, login, password):
        response = requests.post(
            f'{self.base_url}{self.endpoints["courier_login"]}',
            data={"login": login, "password": password}
        )
        return response

    @allure.step("Удаление курьера")
    def delete_courier(self, courier_id):
        requests.delete(
            f'{self.base_url}{self.endpoints["courier_delete"]}'.format(id=courier_id)
        )

    @allure.step("Создание заказа")
    def create_order(self, order_data):
        response = requests.post(
            f'{self.base_url}{self.endpoints["orders"]}',
            json=order_data
        )
        return response

    @allure.step("Отмена заказа по track")
    def cancel_order(self, track):
        response = requests.put(
            f'{self.base_url}{self.endpoints["orders_cancel"]}',
            params={"track": track}
        )
        return response

    @allure.step("Получение списка заказов")
    def get_orders_list(self, courier_id=None, nearest_station=None, limit=None, page=None):
        params = {}
        
        if courier_id:
            params["courierId"] = courier_id
        
        if nearest_station:
            params["nearestStation"] = json.dumps(nearest_station)
        
        if limit is not None:
            params["limit"] = limit
        
        if page is not None:
            params["page"] = page
        
        response = requests.get(
            f'{self.base_url}{self.endpoints["orders"]}',
            params=params
        )
        return response

    @allure.step("Очистка данных курьера")
    def cleanup_courier(self, courier_data):
        login_response = self.login_courier(courier_data["login"], courier_data["password"])
        
        assert login_response.status_code == 200, \
            f"Не удалось авторизоваться для очистки. Код: {login_response.status_code}"
        
        assert "id" in login_response.json(), \
            f"В ответе авторизации нет ID курьера. Ответ: {login_response.json()}"
        
        courier_id = login_response.json()["id"]
        self.delete_courier(courier_id)


api_client = ApiClient()
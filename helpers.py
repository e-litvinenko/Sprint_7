import string
import random
import json
import requests
import allure
from datetime import datetime, timedelta
from constants import BASE_URL, ENDPOINTS


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_data():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }


@allure.step("Создание курьера")
def create_courier(courier_data):
    response = requests.post(
        f'{BASE_URL}{ENDPOINTS["courier"]}',
        data=courier_data
    )
    return response


@allure.step("Авторизация курьера")
def login_courier(login, password):
    response = requests.post(
        f'{BASE_URL}{ENDPOINTS["courier_login"]}',
        data={"login": login, "password": password}
    )
    return response


@allure.step("Удаление курьера")
def delete_courier(courier_id):
    requests.delete(
        f'{BASE_URL}{ENDPOINTS["courier_delete"]}'.format(id=courier_id)
    )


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


@allure.step("Создание заказа")
def create_order(order_data):
    response = requests.post(
        f'{BASE_URL}{ENDPOINTS["orders"]}',
        json=order_data
    )
    return response


@allure.step("Отмена заказа по track")
def cancel_order(track):
    response = requests.put(
        f'{BASE_URL}{ENDPOINTS["orders_cancel"]}',
        params={"track": track}
    )
    return response


@allure.step("Получение списка заказов")
def get_orders_list(courier_id=None, nearest_station=None, limit=None, page=None):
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
        f'{BASE_URL}{ENDPOINTS["orders"]}',
        params=params
    )
    return response
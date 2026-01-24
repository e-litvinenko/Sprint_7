import pytest
import allure
from helpers import api_client


class TestGetOrdersList:
    
    @allure.title("Базовый запрос возвращает список заказов")
    def test_get_orders_base(self):
        with allure.step("Отправка GET запроса на получение списка заказов"):
            response = api_client.get_orders_list()
        
        with allure.step("Проверка кода ответа"):
            assert response.status_code == 200
        
        with allure.step("Проверка тела ответа"):
            data = response.json()
            assert "orders" in data
            assert isinstance(data["orders"], list)
    
    @allure.title("Получение заказов для конкретного курьера")
    def test_get_orders_with_courier_id(self, create_and_delete_courier):
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step(f"Запрос заказов для курьера ID {courier_id}"):
            response = api_client.get_orders_list(courier_id=courier_id)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert "orders" in data
            assert isinstance(data["orders"], list)
    
    @allure.title("Получение заказов для курьера с фильтром по станциям")
    def test_get_orders_with_courier_id_and_stations(self, create_and_delete_courier):
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step(f"Запрос заказов для курьера ID {courier_id} на станциях 1,2"):
            response = api_client.get_orders_list(
                courier_id=courier_id,
                nearest_station=["1", "2"]
            )
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert "orders" in data
            assert isinstance(data["orders"], list)
    
    @allure.title("Получение 10 заказов")
    def test_get_10_orders(self):
        with allure.step("Запрос 10 заказов (limit=10, page=0)"):
            response = api_client.get_orders_list(limit=10, page=0)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert "orders" in data
            assert isinstance(data["orders"], list)
            assert len(data["orders"]) <= 10
    
    @allure.title("Получение 10 заказов возле метро 'Калужская' (110)")
    def test_get_10_orders_near_station_110(self):
        with allure.step("Запрос 10 заказов возле станции 110"):
            response = api_client.get_orders_list(
                limit=10,
                page=0,
                nearest_station=["110"]
            )
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert "orders" in data
            assert isinstance(data["orders"], list)
            assert len(data["orders"]) <= 10
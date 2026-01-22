import pytest
import requests
import json
from conftest import BASE_URL


class TestGetOrdersList:
    
    def test_get_orders_base(self):
        """Базовый запрос возвращает список заказов"""
        response = requests.get(f'{BASE_URL}/orders')
        data = response.json()
        
        assert response.status_code == 200
        assert "orders" in data
        assert isinstance(data["orders"], list)
    
    def test_get_orders_with_courier_id(self):
        """Все активные/завершенные заказы курьера"""
        courier_id = 1  # Предполагаем, что курьер с ID 1 существует
        
        response = requests.get(f'{BASE_URL}/orders?courierId={courier_id}')
        data = response.json()
        
        # Либо 200 с заказами, либо 404 если курьер не найден
        assert response.status_code in [200, 404]
        
        if response.status_code == 200:
            assert "orders" in data
        else:
            assert "message" in data
    
    def test_get_orders_with_courier_id_and_stations(self):
        """Все активные/завершенные заказы курьера на станциях '1' или '2'"""
        courier_id = 1
        stations = ["1", "2"]
        
        response = requests.get(
            f'{BASE_URL}/orders',
            params={
                "courierId": courier_id,
                "nearestStation": json.dumps(stations)
            }
        )
        
        assert response.status_code in [200, 404]
        
        if response.status_code == 200:
            data = response.json()
            assert "orders" in data
    
    def test_get_10_orders(self):
        """10 заказов, доступных для взятия курьером"""
        response = requests.get(f'{BASE_URL}/orders?limit=10&page=0')
        data = response.json()
        
        assert response.status_code == 200
        assert "orders" in data
        assert len(data["orders"]) <= 10
    
    def test_get_10_orders_near_station_110(self):
        """10 заказов, доступных для взятия курьером возле метро 'Калужская'(110)"""
        response = requests.get(
            f'{BASE_URL}/orders',
            params={
                "limit": 10,
                "page": 0,
                "nearestStation": json.dumps(["110"])
            }
        )
        
        data = response.json()
        
        assert response.status_code == 200
        assert "orders" in data
        assert len(data["orders"]) <= 10
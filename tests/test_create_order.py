import pytest
import requests
from conftest import BASE_URL, order_data


class TestCreateOrder:
    """Тесты для ручки создания заказа"""
    
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors_returns_track(self, color, order_data):
        """Создание заказа с разными цветами возвращает track"""
        # Копируем данные, чтобы не модифицировать оригинал
        test_data = order_data.copy()
        
        # Добавляем цвет к данным заказа (включая пустой массив)
        test_data["color"] = color
        
        response = requests.post(f'{BASE_URL}/orders', json=test_data)
        
        assert response.status_code == 201, f"Ошибка для цвета {color}"
        
        data = response.json()
        assert "track" in data, f"Нет track в ответе для цвета {color}"
        assert isinstance(data["track"], int), f"Track не является числом для цвета {color}"
    
    def test_create_order_without_color_field_returns_track(self, order_data):
        """Создание заказа без поля color возвращает track"""
        # Копируем данные, чтобы не модифицировать оригинал
        test_data = order_data.copy()
        
        # Удаляем поле color, если оно есть
        test_data.pop("color", None)
        
        response = requests.post(f'{BASE_URL}/orders', json=test_data)
        
        assert response.status_code == 201
        
        data = response.json()
        assert "track" in data
        assert isinstance(data["track"], int)
import pytest
import allure
from helpers import create_order, generate_order_data, cancel_order

class TestCreateOrder:
    """Тесты для ручки создания заказа"""
    
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    @allure.title("Создание заказа с цветом: {color}")
    def test_create_order_with_different_colors_returns_track(self, color):
        """Проверка создания заказа с разными цветами"""
        # Генерируем данные
        test_data = generate_order_data()
        test_data["color"] = color
        
        # Создаем заказ
        with allure.step(f"Создание заказа с цветом {color}"):
            response = create_order(test_data)
            track = response.json().get("track")
        
        # Проверки статуса
        with allure.step("Проверка кода ответа"):
            assert response.status_code == 201, (
                f"Ожидался код 201, получен {response.status_code}"
            )
        
        # Проверка наличия track
        with allure.step("Проверка наличия track в ответе"):
            data = response.json()
            assert "track" in data, "Отсутствует поле track в ответе"
        
        # Очистка после теста
        cancel_order(track)
    
    @allure.title("Создание заказа без поля color")
    def test_create_order_without_color_field_returns_track(self):
        """Проверка создания заказа без указания цвета"""
        # Генерируем данные без поля color
        test_data = generate_order_data()
        test_data.pop("color", None)
        
        # Создаем заказ
        with allure.step("Создание заказа без цвета"):
            response = create_order(test_data)
            track = response.json().get("track")
        
        # Проверки статуса
        with allure.step("Проверка кода ответа"):
            assert response.status_code == 201, (
                f"Ожидался код 201, получен {response.status_code}"
            )
        
        # Проверка наличия track
        with allure.step("Проверка наличия track в ответе"):
            data = response.json()
            assert "track" in data, "Отсутствует поле track в ответе"
        
        # Очистка после теста
        cancel_order(track)

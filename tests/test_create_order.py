import pytest
import allure
from helpers import DataGenerator, api_client


class TestCreateOrder:
    
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    @allure.title("Создание заказа с цветом: {color}")
    def test_create_order_with_different_colors_returns_track(self, color):
        test_data = DataGenerator.generate_order_data()
        test_data["color"] = color
        
        with allure.step(f"Создание заказа с цветом {color}"):
            response = api_client.create_order(test_data)
            track = response.json().get("track")
        
        with allure.step("Проверка кода ответа"):
            assert response.status_code == 201, (
                f"Ожидался код 201, получен {response.status_code}"
            )
        
        with allure.step("Проверка наличия track в ответе"):
            data = response.json()
            assert "track" in data, "Отсутствует поле track в ответе"
        
        api_client.cancel_order(track)
    
    @allure.title("Создание заказа без поля color")
    def test_create_order_without_color_field_returns_track(self):
        test_data = DataGenerator.generate_order_data()
        test_data.pop("color", None)
        
        with allure.step("Создание заказа без цвета"):
            response = api_client.create_order(test_data)
            track = response.json().get("track")
        
        with allure.step("Проверка кода ответа"):
            assert response.status_code == 201, (
                f"Ожидался код 201, получен {response.status_code}"
            )
        
        with allure.step("Проверка наличия track в ответе"):
            data = response.json()
            assert "track" in data, "Отсутствует поле track в ответе"
        
        api_client.cancel_order(track)
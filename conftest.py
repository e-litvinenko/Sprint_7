import pytest
from helpers import (
    generate_courier_data,
    create_courier,
    login_courier,
    delete_courier,
    generate_order_data,
    create_order,
    cancel_order
)


@pytest.fixture(scope="function")
def create_and_delete_courier():
    """Фикстура для создания и удаления курьера"""
    courier_data = generate_courier_data()
    response = create_courier(courier_data)
    courier_id = login_courier(courier_data["login"], courier_data["password"]).json()["id"]
    yield courier_data, courier_id
    delete_courier(courier_id)


@pytest.fixture
def order_data():
    """Фикстура с тестовыми данными заказа"""
    return generate_order_data()


@pytest.fixture
def create_and_cancel_order():
    """Фикстура для создания и автоматической отмены заказа"""
    # Создаем заказ ДО теста
    order_data = generate_order_data()
    response = create_order(order_data)
    track = response.json()["track"]
    
    # Передаем данные в тест
    yield order_data, track
    
    # Отменяем заказ ПОСЛЕ теста (даже если тест упал)
    cancel_order(track)
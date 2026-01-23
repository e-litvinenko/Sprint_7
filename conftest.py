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
    courier_data = generate_courier_data()
    response = create_courier(courier_data)
    courier_id = login_courier(courier_data["login"], courier_data["password"]).json()["id"]
    yield courier_data, courier_id
    delete_courier(courier_id)


@pytest.fixture
def order_data():
    return generate_order_data()


@pytest.fixture
def create_and_cancel_order():
    order_data = generate_order_data()
    response = create_order(order_data)
    track = response.json()["track"]
    
    yield order_data, track
    
    cancel_order(track)
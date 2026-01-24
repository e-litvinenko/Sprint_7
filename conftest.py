import pytest
from helpers import DataGenerator, api_client


@pytest.fixture(scope="function")
def create_and_delete_courier():
    courier_data = DataGenerator.generate_courier_data()
    response = api_client.create_courier(courier_data)
    courier_id = api_client.login_courier(courier_data["login"], courier_data["password"]).json()["id"]
    yield courier_data, courier_id
    api_client.delete_courier(courier_id)


@pytest.fixture
def create_and_cancel_order():
    order_data = DataGenerator.generate_order_data()
    response = api_client.create_order(order_data)
    track = response.json()["track"]
    
    yield order_data, track
    
    api_client.cancel_order(track)
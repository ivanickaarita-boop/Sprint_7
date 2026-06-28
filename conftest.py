import pytest

from api_client import CourierApi, delete_courier_by_credentials
from generator import generate_courier_data


@pytest.fixture
def courier_data():
    return generate_courier_data()


@pytest.fixture
def created_courier():
    payload = generate_courier_data()
    CourierApi.create_courier(payload)

    yield payload

    delete_courier_by_credentials(
        payload["login"],
        payload["password"]
    )
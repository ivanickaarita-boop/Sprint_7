import allure
import pytest

from api_client import OrderApi
from data import BASE_ORDER_PAYLOAD, ORDER_DATA


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Можно создать заказ с разными вариантами цвета")
    @pytest.mark.parametrize("colors", ORDER_DATA)
    def test_create_order_with_different_colors_returns_track(self, colors):
        payload = BASE_ORDER_PAYLOAD.copy()
        payload["color"] = colors

        response = OrderApi.create_order(payload)

        assert response.status_code == 201
        assert "track" in response.json()
import allure

from api_client import CourierApi, delete_courier_by_credentials
from data import (
    EXPECTED_CREATE_COURIER_SUCCESS_RESPONSE,
    EXPECTED_DUPLICATE_COURIER_MESSAGE,
    EXPECTED_CREATE_COURIER_WITHOUT_REQUIRED_FIELD_MESSAGE,
)


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, courier_data):
        response = CourierApi.create_courier(courier_data)

        assert response.status_code == 201
        assert response.json() == EXPECTED_CREATE_COURIER_SUCCESS_RESPONSE

        delete_courier_by_credentials(
            courier_data["login"],
            courier_data["password"]
        )

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_two_identical_couriers_returns_error(self, created_courier):
        response = CourierApi.create_courier(created_courier)

        assert response.status_code == 409
        assert response.json()["message"] == EXPECTED_DUPLICATE_COURIER_MESSAGE

    @allure.title("Нельзя создать курьера без логина")
    def test_create_courier_without_login_returns_error(self, courier_data):
        courier_data.pop("login")

        response = CourierApi.create_courier(courier_data)

        assert response.status_code == 400
        assert response.json()["message"] == EXPECTED_CREATE_COURIER_WITHOUT_REQUIRED_FIELD_MESSAGE

    @allure.title("Нельзя создать курьера без пароля")
    def test_create_courier_without_password_returns_error(self, courier_data):
        courier_data.pop("password")

        response = CourierApi.create_courier(courier_data)

        assert response.status_code == 400
        assert response.json()["message"] == EXPECTED_CREATE_COURIER_WITHOUT_REQUIRED_FIELD_MESSAGE
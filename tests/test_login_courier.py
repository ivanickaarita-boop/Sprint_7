import allure

from api_client import CourierApi
from data import (
    EXPECTED_LOGIN_WITHOUT_REQUIRED_FIELD_MESSAGE,
    EXPECTED_LOGIN_WITH_WRONG_DATA_MESSAGE,
)


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, created_courier):
        response = CourierApi.login_courier({
            "login": created_courier["login"],
            "password": created_courier["password"]
        })

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Нельзя авторизоваться без логина")
    def test_login_without_login_returns_error(self, created_courier):
        response = CourierApi.login_courier({
            "password": created_courier["password"]
        })

        assert response.status_code == 400
        assert response.json()["message"] == EXPECTED_LOGIN_WITHOUT_REQUIRED_FIELD_MESSAGE

    @allure.title("Нельзя авторизоваться с неверным логином")
    def test_login_with_wrong_login_returns_error(self, created_courier):
        response = CourierApi.login_courier({
            "login": "wrong_login",
            "password": created_courier["password"]
        })

        assert response.status_code == 404
        assert response.json()["message"] == EXPECTED_LOGIN_WITH_WRONG_DATA_MESSAGE

    @allure.title("Нельзя авторизоваться с неверным паролем")
    def test_login_with_wrong_password_returns_error(self, created_courier):
        response = CourierApi.login_courier({
            "login": created_courier["login"],
            "password": "wrong_password"
        })

        assert response.status_code == 404
        assert response.json()["message"] == EXPECTED_LOGIN_WITH_WRONG_DATA_MESSAGE

    @allure.title("Нельзя авторизоваться под несуществующим пользователем")
    def test_login_non_existent_courier_returns_error(self):
        response = CourierApi.login_courier({
            "login": "not_existing_login_12345",
            "password": "not_existing_password_12345"
        })

        assert response.status_code == 404
        assert response.json()["message"] == EXPECTED_LOGIN_WITH_WRONG_DATA_MESSAGE
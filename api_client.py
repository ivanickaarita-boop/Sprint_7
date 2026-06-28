import requests

from urls import BASE_URL, CREATE_COURIER, LOGIN_COURIER, CREATE_ORDER, GET_ORDERS


class CourierApi:
    @staticmethod
    def create_courier(payload):
        return requests.post(f"{BASE_URL}{CREATE_COURIER}", data=payload)

    @staticmethod
    def login_courier(payload):
        return requests.post(f"{BASE_URL}{LOGIN_COURIER}", data=payload)

    @staticmethod
    def delete_courier(courier_id):
        return requests.delete(f"{BASE_URL}{CREATE_COURIER}/{courier_id}")


class OrderApi:
    @staticmethod
    def create_order(payload):
        return requests.post(f"{BASE_URL}{CREATE_ORDER}", json=payload)

    @staticmethod
    def get_orders():
        return requests.get(f"{BASE_URL}{GET_ORDERS}")


def login_and_get_id(login, password):
    response = CourierApi.login_courier({
        "login": login,
        "password": password
    })

    return response.json()["id"]


def delete_courier_by_credentials(login, password):
    courier_id = login_and_get_id(login, password)
    return CourierApi.delete_courier(courier_id)
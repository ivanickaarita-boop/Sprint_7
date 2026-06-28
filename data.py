ORDER_DATA = [
    ["BLACK"],
    ["GREY"],
    ["BLACK", "GREY"],
    []
]

BASE_ORDER_PAYLOAD = {
    "firstName": "Иван",
    "lastName": "Иванов",
    "address": "Москва, улица Ленина, 1",
    "metroStation": 4,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-07-01",
    "comment": "Позвонить за час"
}

EXPECTED_CREATE_COURIER_SUCCESS_RESPONSE = {"ok": True}
EXPECTED_DUPLICATE_COURIER_MESSAGE = "Этот логин уже используется. Попробуйте другой."
EXPECTED_CREATE_COURIER_WITHOUT_REQUIRED_FIELD_MESSAGE = "Недостаточно данных для создания учетной записи"

EXPECTED_LOGIN_WITHOUT_REQUIRED_FIELD_MESSAGE = "Недостаточно данных для входа"
EXPECTED_LOGIN_WITH_WRONG_DATA_MESSAGE = "Учетная запись не найдена"
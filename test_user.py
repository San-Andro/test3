import allure
from base_request import BaseRequest
from user_model import UserModel

BASE_URL = "https://petstore.swagger.io/v2"
BASE_request = BaseRequest(BASE_URL)

allure.feature("userAPI")
allure.story("Создание, получение, обновление и удаление пользователя")


def test_user_crud():
    username = "student5"

    user = UserModel(
        id = 1,
        username = username,
        firstName = "testName",
        lastName = "testLastName",
        email = "test@test.com",
        password = "12345",
        phone = "+1 234 567 89 10",
        userStatus = 1
    )

    with allure.step("Создание пользователя"):
        resp = BASE_request.post("user", user.model_dump())
        assert resp.status_code == 200

    with allure.step("Получение пользователя"):
        resp = BASE_request.get("user", username)
        assert resp.status_code in (200, 404)

    with allure.step("Обновление пользователя"):
        updated_user = user.model_copy()
        updated_user.firstName = "testName2"
        updated_user.lastName = "testLastName2"
        updated_user.email = "test2@test.com"
        resp = BASE_request.put("user", username, updated_user.model_dump())
        assert resp.status_code == 200

    with allure.step("Удаление пользователя"):
        resp = BASE_request.delete("user", username)
        assert resp.status_code == 200
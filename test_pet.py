import allure
from base_request import BaseRequest
from pet_model import PetModel

BASE_URL = "https://petstore.swagger.io/v2"
BASE_request = BaseRequest(BASE_URL)

allure.feature("petAPI")
allure.story("Создание, получение, обновление и удаление пета")


def test_pet_crud():
    pet_id = 1

    pet = PetModel(
        id = pet_id,
        name = "testName",
        category = {"id": 1, "name": "testCategory"},
        photoUrls = ["https://test.com/test1.jpg", "https://test.com/test2.jpg"],
        tags = [{"id": 1, "name": "testTag1"}, {"id": 2, "name": "testTag2"}],
        status = "test"
    )

    with allure.step("Создание пета"):
        resp = BASE_request.post("pet", pet.model_dump())
        assert resp.status_code == 200

    with allure.step("Получение пета"):
        resp = BASE_request.get("pet", pet_id)
        assert resp.status_code == 200

    with allure.step("Обновление пета"):
        updated_pet = pet.model_copy()
        updated_pet.name = "testName2"
        updated_pet.status = "test2"
        updated_pet.tags = [{"id": 3, "name": "testTag3"}]
        resp = BASE_request.put("pet", body=updated_pet.model_dump())
        assert resp.status_code == 200

    with allure.step("Удаление пета"):
        resp = BASE_request.delete("pet", pet_id)
        assert resp.status_code == 200
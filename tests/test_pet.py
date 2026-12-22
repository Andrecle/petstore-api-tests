import pytest
import allure
from tools.allure.tags import AllureTag
from tools.allure.labels import AllureEpic, AllureFeature, AllureStory
from allure_commons.types import Severity
from clients.pet.pet_client import PetClient
from clients.pet.pet_schema import PetCreateRequestSchema, PetUpdateResponseSchema, PetFindByPetIdResponseSchema, PetFindByStatusResponseSchema, PetUploadImageResponse, PetCreateResponseSchema, GetPetResponseSchema, PetUpdateRequestSchema, PetCategorySchema, PetTagSchema
from conftest import pet_client
from tools.assertions.base import assert_status_code
from tools.assertions.pet import assert_pet_data
from clients.pet.pet_schema import PetStatus
from http import HTTPStatus
from tools.routes import APIRoutes
from tools.fakers import fake
from config import settings

@allure.tag(AllureTag.PET)
@allure.epic(AllureEpic.PETSTORE)
@allure.feature(AllureFeature.PET)
class TestPet:
    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.contract
    @pytest.mark.smoke
    @allure.title("Create pet with minimum data")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.CONTRACT, AllureTag.SMOKE, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_create_pet_with_min(self,pet_client: PetClient):
        """
        PET_001
        Проверка создания питомца с минимальными данными
        """
        request = PetCreateRequestSchema(id=None, category=None, tags=None, status=None)
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = PetCreateResponseSchema.model_validate_json(response.text)

        assert_pet_data(response_data, request)

        response_get_pet = pet_client.get_pet_api(response_data.id)
        assert_status_code(response_get_pet.status_code, HTTPStatus.OK)
        response_get_user_data = GetPetResponseSchema.model_validate_json(response_get_pet.text)

        assert_pet_data(response_get_user_data, request)

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.contract
    @allure.tag(AllureTag.FUNCTIONAL,AllureTag.POSITIVE,AllureTag.CONTRACT,AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.title("Create pet with full data")
    @allure.severity(Severity.CRITICAL)
    def test_create_pet_with_full(self,pet_client: PetClient):
        """
        PET_002
        Проверка создания питомца с полными данными
        """
        request = PetCreateRequestSchema()
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = PetCreateResponseSchema.model_validate_json(response.text)

        assert_pet_data(response_data, request)

        response_get_pet = pet_client.get_pet_api(response_data.id)
        assert_status_code(response_get_pet.status_code, HTTPStatus.OK)
        response_get_user_data = GetPetResponseSchema.model_validate_json(response_get_pet.text)

        assert_pet_data(response_get_user_data, request)

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.contract
    @allure.title("Create pet with all possible statuses")
    @allure.tag(AllureTag.FUNCTIONAL,AllureTag.POSITIVE,AllureTag.CONTRACT,AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_create_pet_with_all_status(self,pet_client: PetClient):
        """
        PET_003
        Проверка создания питомца со всеми тремя статусами available, pending, sold
        """
        request_1 = PetCreateRequestSchema(status=PetStatus.AVAILABLE)
        request_2 = PetCreateRequestSchema(status=PetStatus.PENDING)
        request_3 = PetCreateRequestSchema(status=PetStatus.SOLD)

        response_1 = pet_client.create_pet_api(request_1)
        response_2 = pet_client.create_pet_api(request_2)
        response_3 = pet_client.create_pet_api(request_3)

        assert_status_code(response_1.status_code, HTTPStatus.OK)
        assert_status_code(response_2.status_code, HTTPStatus.OK)
        assert_status_code(response_3.status_code, HTTPStatus.OK)

        response_data_1 = PetCreateResponseSchema.model_validate_json(response_1.text)
        response_data_2 = PetCreateResponseSchema.model_validate_json(response_2.text)
        response_data_3 = PetCreateResponseSchema.model_validate_json(response_3.text)

        assert_pet_data(response_data_1, request_1)
        assert_pet_data(response_data_2, request_2)
        assert_pet_data(response_data_3, request_3)


    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API принимает создание питомца без поля name, хотя по контракту это поле обязательно. API возвращает 200",
        strict=True
    )
    @allure.title("Create pet without name")
    @allure.tag(AllureTag.FUNCTIONAL,AllureTag.NEGATIVE,AllureTag.CONTRACT,AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_pet_without_name(self,pet_client: PetClient):
        """
        PET_004
        Проверка создания питомца без поля name
        """
        request = PetCreateRequestSchema(name=None)
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API принимает создание питомца без поля photoUrl, хотя по контракту это поле обязательно. API возвращает 200",
        strict=True
    )
    @allure.title("Create pet without photo urls")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_pet_without_photo_urls(self,pet_client: PetClient):
        """
        PET_005
        Проверка создания питомца без поля photoUrl
        """
        request = PetCreateRequestSchema(photo_urls=None)
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API принимает создание питомца с пустым полем name, API возвращает 200",
        strict=True
    )
    @allure.title("Create pet with empty name")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_create_pet_with_empty_name(self,pet_client: PetClient):
        """
        PET_006
        Проверка создания питомца c пустым полем name
        """
        request = PetCreateRequestSchema(name="")
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.boundary
    @pytest.mark.xfail(
        reason="API принимает создание питомца с пустым списком photoUrls, API возвращает 200",
        strict=True
    )
    @allure.title("Create pet with empty photo urls")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.BOUNDARY, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_create_pet_with_empty_photo_urls(self,pet_client: PetClient):
        """
        PET_007
        Проверка создания питомца с пустым списком photoUrls
        """
        request = PetCreateRequestSchema(photo_urls=[])
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API принимает создание питомца с некорректным status, API возвращает 200",
        strict=True
    )
    @allure.title("Create pet with invalid status")
    @allure.severity(Severity.CRITICAL)
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    def test_create_pet_with_invalid_status(self,pet_client: PetClient):
        """
        PET_008
        Проверка создания питомца с некорректным status
        """
        request = PetCreateRequestSchema(status=PetStatus.BAD_STATUS_FOR_TEST)
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API выдает 500 вместо ожидаемого 400, не проходит валидация int на сервере для id",
        strict=True
    )
    @allure.title("Create pet with id=abc")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_create_pet_with_invalid_id(self,pet_client: PetClient):
        """
        PET_009
        Проверка создания питомца с буквенным id
        """
        request = PetCreateRequestSchema(id="abc")
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API выдает 200 вместо ожидаемого 400, не проходит валидация int на сервере для id",
        strict=True
    )
    @allure.title("Create pet with id=-1")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_create_pet_with_negative_id(self,pet_client: PetClient):
        """
        PET_010
        Проверка создания питомца с отрицательным id
        """
        request = PetCreateRequestSchema(id=-1)
        response = pet_client.create_pet_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @allure.title("Create pet with broken body")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_pet_with_broken_body(self, pet_client: PetClient):
        """
        PET-011
        Создание питомца с некорректным телом запроса.
        """
        response = pet_client.post(
            APIRoutes.PET,
            content='{"id": 123, "name": "Rex", "status": ',
            headers={"Content-Type": "application/json"}
        )

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @allure.title("Create pet with empty body")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_pet_with_empty_body(self, pet_client: PetClient):
        """
        PET-012
        Создание питомца с пустым телом запроса.
        """
        response = pet_client.post(
            APIRoutes.PET, headers={"Content-Type": "application/json"}
        )

        assert_status_code(response.status_code, HTTPStatus.METHOD_NOT_ALLOWED)

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @allure.title("Update pet")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.SMOKE, AllureTag.REGRESSION, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_update_pet_valid(self,pet_client: PetClient,function_pet: PetCreateRequestSchema):
        """
        PET-013
        Обновление существующего питомца.
        """
        response_get = pet_client.get_pet_api(function_pet.id)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        pet_data = PetCreateResponseSchema.model_validate_json(response_get.text)

        update_request = PetUpdateRequestSchema(
            id=pet_data.id,
            category=PetCategorySchema(
                id=1,
                name="Updated category"
            ),
            name="Updated",
            photo_urls=["https://example.com/updated.jpg"],
            tags=[
                PetTagSchema(
                    id=1,
                    name="Updated tag"
                )
            ],
            status=PetStatus.AVAILABLE
        )

        response = pet_client.put_pet_api(
            update_request
        )
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = pet_client.get_pet_api(function_pet.id)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response_data = PetUpdateResponseSchema.model_validate_json(response_get.text)
        assert_pet_data(response_data, update_request)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API выдает 200 вместо ожидаемого 404, создает нового питомца учитывая что в самом начале есть проверка на его отсутствие и получает корректное 404",
        strict=True
    )
    @allure.title("Update non-existent pet ")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_update_none_pet(self,pet_client: PetClient,function_pet: PetCreateRequestSchema):
        """
        PET-014
        Обновление не существующего питомца.
        """
        fake_id = fake.order_id_fake()
        response_get = pet_client.get_pet_api(fake_id)
        assert_status_code(response_get.status_code, HTTPStatus.NOT_FOUND)


        update_request = PetUpdateRequestSchema(
            id=fake_id,
            category=PetCategorySchema(
                id=1,
                name="Updated category"
            ),
            name="Updated",
            photo_urls=["https://example.com/updated.jpg"],
            tags=[
                PetTagSchema(
                    id=1,
                    name="Updated tag"
                )
            ],
            status=PetStatus.AVAILABLE
        )

        response = pet_client.put_pet_api(
            update_request
        )
        assert_status_code(response.status_code, HTTPStatus.NOT_FOUND)


    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.regression
    @allure.title("Update pet status")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.REGRESSION, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_update_pet_status_valid(self,pet_client: PetClient,function_pet: PetCreateRequestSchema):
        """
        PET-015
        Обновление корректного статуса существующего питомца.
        """
        response_get = pet_client.get_pet_api(function_pet.id)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        pet_data = PetCreateResponseSchema.model_validate_json(response_get.text)

        update_request = PetUpdateRequestSchema(
            id=pet_data.id,
            category=PetCategorySchema(
                id=1,
                name="Updated category"
            ),
            name="Updated",
            photo_urls=["https://example.com/updated.jpg"],
            tags=[
                PetTagSchema(
                    id=1,
                    name="Updated tag"
                )
            ],
            status=PetStatus.SOLD
        )

        response = pet_client.put_pet_api(
            update_request
        )
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = pet_client.get_pet_api(function_pet.id)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response_data = PetUpdateResponseSchema.model_validate_json(response_get.text)
        assert_pet_data(response_data, update_request)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="API принимает обновление питомца с некорректным status, API возвращает 200",
        strict=True
    )
    @allure.title("Update pet status not valid")
    @allure.severity(Severity.NORMAL)
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.REGRESSION, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    def test_update_pet_status_not_valid(self,pet_client: PetClient,function_pet: PetCreateRequestSchema):
        """
        PET-016
        Обновление статуса питомца не корректным status.
        """
        response_get = pet_client.get_pet_api(function_pet.id)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        pet_data = PetCreateResponseSchema.model_validate_json(response_get.text)

        update_request = PetUpdateRequestSchema(
            id=pet_data.id,
            category=PetCategorySchema(
                id=1,
                name="Updated category"
            ),
            name="Updated",
            photo_urls=["https://example.com/updated.jpg"],
            tags=[
                PetTagSchema(
                    id=1,
                    name="Updated tag"
                )
            ],
            status=PetStatus.BAD_STATUS_FOR_TEST
        )

        response = pet_client.put_pet_api(
            update_request
        )
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)


    @pytest.mark.functional
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.regression
    @allure.title("Get existing pet")
    @allure.severity(Severity.BLOCKER)
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.SMOKE, AllureTag.POSITIVE, AllureTag.REGRESSION, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    def test_get_existing_pet(self,pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-017
        Получение существующего питомца.
        """

        response = pet_client.get_pet_api(function_pet.id)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = PetCreateResponseSchema.model_validate_json(response.text)

        assert_pet_data(response_data, function_pet)

    @pytest.mark.functional
    @pytest.mark.negative
    @allure.title("Get existing pet invalid id")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_get_existing_pet_invalid_id(self,pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-018
        Получение не существующего питомца.
        """
        fake_id = fake.order_id_fake()
        response_get = pet_client.get_pet_api(fake_id)
        assert_status_code(response_get.status_code, HTTPStatus.NOT_FOUND)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.boundary
    @pytest.mark.xfail(
        reason="API принимает отрицательный id и выдает 404, вместо 400",
        strict=True
    )
    @allure.title("Get existing pet with id=-1")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.BOUNDARY, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_get_existing_pet_negative_id(self,pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-019
        Получение питомца по отрицательному id.
        """
        response_get = pet_client.get_pet_api(-1)
        assert_status_code(response_get.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.boundary
    @pytest.mark.xfail(
        reason="API принимает буквенный id и выдает 404, вместо 400",
        strict=True
    )
    @allure.title("Get existing pet with id=abc")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_get_existing_pet_not_digit_id(self,pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-020
        Получение питомца по буквенному id.
        """
        response_get = pet_client.get_pet_api("abc")
        assert_status_code(response_get.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.contract
    @pytest.mark.regression
    @allure.title("Find pet by status=available")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.CONTRACT, AllureTag.REGRESSION, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_find_pet_by_status_available(self, pet_client: PetClient):
        """
        PET-021
        Поиск питомцев со статусом available.
        """
        response = pet_client.get_pet_by_status_api(PetStatus.AVAILABLE)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = PetFindByStatusResponseSchema.model_validate_json(response.text)

        for pet in response_data.root:
            assert pet.status == PetStatus.AVAILABLE

    @pytest.mark.functional
    @pytest.mark.positive
    @allure.title("Find pet by status=pending, status=sold")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_find_pet_by_status_pending_and_sold(self, pet_client: PetClient):
        """
        PET-022
        Поиск питомцев со статусом pending, sold.
        """
        response_1 = pet_client.get_pet_by_status_api(PetStatus.PENDING)
        response_2 = pet_client.get_pet_by_status_api(PetStatus.SOLD)

        assert_status_code(response_1.status_code, HTTPStatus.OK)
        assert_status_code(response_2.status_code, HTTPStatus.OK)

        response_data_1 = PetFindByStatusResponseSchema.model_validate_json(response_1.text)
        response_data_2 = PetFindByStatusResponseSchema.model_validate_json(response_2.text)

        for pet in response_data_1.root:
            assert pet.status == PetStatus.PENDING

        for pet in response_data_2.root:
            assert pet.status == PetStatus.SOLD

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API принимает не правильный статус и выдает 200, вместо 400",
        strict=True
    )
    @allure.title("Find pet by status=invalid")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.GET_ENTITIES)
    @allure.story(AllureStory.GET_ENTITIES)
    @allure.severity(Severity.NORMAL)
    def test_find_pet_by_status_invalid(self, pet_client: PetClient):
        """
        PET-023
        Поиск питомцев с неправильным статусом
        """
        response = pet_client.get_pet_by_status_api(PetStatus.BAD_STATUS_FOR_TEST)

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.xfail(
        reason="В полученном ответе есть только первый указанный статус, остальные игнорируются",
        strict=True
    )
    @allure.title("Find pet by two statuses=available and pending")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.GET_ENTITIES)
    @allure.story(AllureStory.GET_ENTITIES)
    @allure.severity(Severity.NORMAL)
    def test_find_pet_by_two_statuses(self, pet_client: PetClient):
        """
        PET-024
        Поиск питомцев со статусами available и pending.
        """
        statuses = [PetStatus.AVAILABLE, PetStatus.PENDING]

        response = pet_client.get_pet_by_status_api(statuses)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = PetFindByStatusResponseSchema.model_validate_json(response.text)

        actual_statuses = {pet.status for pet in response_data.root}

        assert actual_statuses == set(statuses)

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.integration
    @allure.title("Delete pet")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.SMOKE, AllureTag.REGRESSION, AllureTag.INTEGRATION, AllureTag.DELETE_ENTITY)
    @allure.story(AllureStory.DELETE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_delete_pet_valid(self,pet_client: PetClient,function_pet: PetCreateRequestSchema):
        """
        PET-025
        Удаление существующего питомца.
        """
        response_get = pet_client.get_pet_api(function_pet.id)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response = pet_client.delete_pet_api(function_pet.id)
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = pet_client.get_pet_api(function_pet.id)
        assert_status_code(response_get.status_code, HTTPStatus.NOT_FOUND)

    @pytest.mark.functional
    @pytest.mark.positive
    @allure.title("Update pet name with form")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_update_pet_name_with_form(self, pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-026
        Обновление имени питомца через форму.
        """
        new_name = fake.first_name()

        response = pet_client.update_pet_by_id_api(function_pet.id, new_name, function_pet.status)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = pet_client.get_pet_api(function_pet.id)

        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response_data = PetCreateResponseSchema.model_validate_json(response_get.text)

        assert response_data.name == new_name

    @pytest.mark.functional
    @pytest.mark.positive
    @allure.title("Update pet status with form")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_update_pet_status_with_form(self, pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-027
        Обновление имени питомца через форму.
        """
        new_status = PetStatus.SOLD

        response = pet_client.update_pet_by_id_api(function_pet.id, new_status, function_pet.status)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = pet_client.get_pet_api(function_pet.id)

        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response_data = PetCreateResponseSchema.model_validate_json(response_get.text)

        assert response_data.name == new_status

    @pytest.mark.functional
    @pytest.mark.negative
    @allure.title("Update pet name with form and with invalid id")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_update_pet_name_with_form_invalid(self, pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-028
        Обновление имени питомца c неправильным id через форму.
        """
        new_name = fake.first_name()

        response = pet_client.update_pet_by_id_api(fake.order_id_fake(), new_name, function_pet.status)

        assert_status_code(response.status_code, HTTPStatus.NOT_FOUND)

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.integration
    @allure.title("Upload pet image")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.IMAGE, AllureTag.INTEGRATION)
    @allure.story(AllureStory.UPLOAD_IMAGE)
    @allure.severity(Severity.NORMAL)
    def test_upload_pet_image(self, pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-029
        Загрузка изображения питомца.
        """
        additional_metadata = "Test image upload"

        response = pet_client.upload_pet_image_api(
            pet_id=function_pet.id,
            image_path=str(settings.test_data.image_png_file),
            additional_metadata=additional_metadata
        )

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = PetUploadImageResponse.model_validate_json(response.text)

        assert response_data.code == HTTPStatus.OK
        assert response_data.message is not None
        assert additional_metadata in response_data.message
        assert "Uploaded" in response_data.message

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @allure.title("Upload pet image without file")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.IMAGE)
    @allure.story(AllureStory.UPLOAD_IMAGE)
    @allure.severity(Severity.TRIVIAL)
    def test_upload_pet_image_without_file(self,pet_client: PetClient,function_pet: PetCreateRequestSchema):
        """
        PET-030
        Попытка загрузить изображение без файла.
        """
        additional_metadata = "Test image upload"

        response = pet_client.upload_pet_image_without_file_api(
            pet_id=function_pet.id,
            additional_metadata=additional_metadata
        )

        assert_status_code(response.status_code, HTTPStatus.UNSUPPORTED_MEDIA_TYPE)


    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API возвращает 200, хотя id питомца не существует, ожидается 404",
        strict=True
    )
    @allure.title("Upload pet image with invalid id")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.IMAGE)
    @allure.story(AllureStory.UPLOAD_IMAGE)
    @allure.severity(Severity.NORMAL)
    def test_upload_pet_image_not_valid_id(self, pet_client: PetClient, function_pet: PetCreateRequestSchema):
        """
        PET-031
        Загрузка изображения питомца на несуществующий id.
        """
        additional_metadata = "Test image upload"

        response = pet_client.upload_pet_image_api(
            pet_id=fake.order_id_fake(),
            image_path=str(settings.test_data.image_png_file),
            additional_metadata=additional_metadata
        )

        assert_status_code(response.status_code, HTTPStatus.NOT_FOUND)






import pytest
import allure

from allure_commons.types import Severity
from tools.allure.tags import AllureTag
from tools.allure.labels import AllureStory,AllureFeature,AllureEpic
from clients.store.store_client import StoreClient
from clients.store.store_schema import StoreOrderRequestSchema, StoreOrderResponseSchema
from clients.store.store_schema import OrderStatus
from tools.assertions.base import assert_status_code
from tools.assertions.store import assert_store_data
from http import HTTPStatus
from tools.routes import APIRoutes
from tools.fakers import fake

@allure.epic(AllureEpic.PETSTORE)
@allure.feature(AllureFeature.STORE)
@allure.tag(AllureTag.STORE)
class TestStore:
    @pytest.mark.contract
    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @allure.title("Create order")
    @allure.tag(AllureTag.CONTRACT,AllureTag.FUNCTIONAL,AllureTag.POSITIVE,AllureTag.SMOKE,AllureTag.REGRESSION,AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_create_order_valid(self, store_client: StoreClient):
        """
        STORE_001
        Проверка создания заказа со всеми валидными данными
        """
        request = StoreOrderRequestSchema()
        response = store_client.place_order_api(request)

        assert_status_code(response.status_code, HTTPStatus.OK)
        response_data = StoreOrderResponseSchema.model_validate_json(response.text)

        assert_store_data(response_data, request)

    @pytest.mark.contract
    @pytest.mark.functional
    @pytest.mark.positive
    @allure.title("Create order with all valid status")
    @allure.tag(AllureTag.CONTRACT, AllureTag.FUNCTIONAL, AllureTag.POSITIVE,AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_create_order_check_all_status(self, store_client: StoreClient):
        """
        STORE_002
        Проверка создания заказа со всеми валидными статусами
        """
        request_1 = StoreOrderRequestSchema(status=OrderStatus.PLACED)
        request_2 = StoreOrderRequestSchema(status=OrderStatus.APPROVED)
        request_3 = StoreOrderRequestSchema(status=OrderStatus.DELIVERED)

        response_1 = store_client.place_order_api(request_1)
        response_2 = store_client.place_order_api(request_2)
        response_3 = store_client.place_order_api(request_3)

        assert_status_code(response_1.status_code, HTTPStatus.OK)
        assert_status_code(response_2.status_code, HTTPStatus.OK)
        assert_status_code(response_3.status_code, HTTPStatus.OK)

        response_data_1 = StoreOrderResponseSchema.model_validate_json(response_1.text)
        response_data_2 = StoreOrderResponseSchema.model_validate_json(response_2.text)
        response_data_3 = StoreOrderResponseSchema.model_validate_json(response_3.text)

        assert_store_data(response_data_1, request_1)
        assert_store_data(response_data_2, request_2)
        assert_store_data(response_data_3, request_3)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.boundary
    @pytest.mark.xfail(
        reason="API принимает создание заказа с нулевым quantity и выдает 200",
        strict=True
    )
    @allure.title("Create order with quantity=0")
    @allure.severity(Severity.NORMAL)
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.BOUNDARY, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    def test_create_order_with_quantity_zero(self, store_client: StoreClient):
        """
        STORE_003
        Проверка создания заказа с quantity = 0
        """
        request = StoreOrderRequestSchema(quantity=0)
        response = store_client.place_order_api(request)

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.boundary
    @pytest.mark.xfail(
        reason="API принимает создание заказа с отрицательным quantity и выдает 200",
        strict=True
    )
    @allure.title("Create order with quantity=-1")
    @allure.severity(Severity.NORMAL)
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.BOUNDARY, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    def test_create_order_with_quantity_negative(self, store_client: StoreClient):
        """
        STORE_004
        Проверка создания заказа с quantity = -1
        """
        request = StoreOrderRequestSchema(quantity=-1)
        response = store_client.place_order_api(request)

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.boundary
    @pytest.mark.xfail(
        reason="API принимает создание заказа с недопустимым status по Enum и выдает 200",
        strict=True
    )
    @allure.title("Create order with invalid status")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.BOUNDARY, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_order_with_invalid_status(self, store_client: StoreClient):
        """
        STORE_005
        Проверка создания заказа с недопустимым статусом по Enum на petstore
        """
        request = StoreOrderRequestSchema(status=OrderStatus.BAD_STATUS_FOR_TEST)
        response = store_client.place_order_api(request)

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)


    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API выдает 415 вместо ожидаемого 400",
        strict=True
    )
    @allure.title("Create order without body")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_order_without_body(self, store_client: StoreClient):
        """
        STORE-006
        Создание заказа без тела запроса.
        """
        response = store_client.post(APIRoutes.STORE)

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @allure.title("Create order with empty body")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_order_with_empty_body(self, store_client: StoreClient):
        """
        STORE-006_1
        Создание заказа с пустым телом запроса.
        """
        response = store_client.post(APIRoutes.STORE, headers={"Content-Type": "application/json"})

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @allure.title("Create order with broken body")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_order_with_broken_body(self, store_client: StoreClient):
        """
        STORE-007
        Создание заказа с некорректным телом запроса.
        """
        response = store_client.post(
            APIRoutes.STORE,
            content='{"id": 123, "petId": 1, "quantity": ',
            headers={"Content-Type": "application/json"}
        )

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.regression
    @allure.title("Get store order")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.SMOKE, AllureTag.REGRESSION, AllureTag.POSITIVE, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_get_store_order_valid(self,store_client: StoreClient,function_store: StoreOrderRequestSchema):
        """
        STORE-008
        Получение существующего заказа.
        """
        response = store_client.get_order_api(function_store.id)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = StoreOrderResponseSchema.model_validate_json(response.text)

        assert_store_data(response_data, function_store)

    @pytest.mark.functional
    @pytest.mark.negative
    @allure.title("Get not existing store order")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_get_store_order_invalid(self,store_client: StoreClient,function_store: StoreOrderRequestSchema):
        """
        STORE-009
        Получение не существующего заказа.
        """
        response = store_client.get_order_api(fake.order_id_fake)

        assert_status_code(response.status_code, HTTPStatus.NOT_FOUND)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API выдает 404 вместо ожидаемого 400, не проходит валидация int на сервере для id",
        strict=True
    )
    @allure.title("Get store order with id=abc")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_get_store_order_with_not_int_id(self,store_client: StoreClient,function_store: StoreOrderRequestSchema):
        """
        STORE-010
        Получение заказа с буквенным id.
        """
        response = store_client.get_order_api("abc")

        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.integration
    @allure.title("Delete order")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.SMOKE, AllureTag.REGRESSION, AllureTag.INTEGRATION, AllureTag.DELETE_ENTITY)
    @allure.story(AllureStory.DELETE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_delete_order_valid(self,store_client: StoreClient,function_store: StoreOrderRequestSchema):
        """
        STORE-011
        Удаление существующего заказа.
        """
        response_get = store_client.get_order_api(function_store.id)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response = store_client.delete_order_api(function_store.id)
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = store_client.get_order_api(function_store.id)
        assert_status_code(response_get.status_code, HTTPStatus.NOT_FOUND)
        """
        STORE-012
        Удаление заказа еще раз.
        """
        response_again = store_client.delete_order_api(function_store.id)
        assert_status_code(response_again.status_code, HTTPStatus.NOT_FOUND)


    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.contract
    @allure.title("Get inventory with valid api key")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.CONTRACT, AllureTag.SMOKE, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_get_inventory_with_valid_api_key(self, store_client: StoreClient):
        """
        STORE-013
        Получение инвентаря с валидным api key.
        """
        response = store_client.get_inventory_api()
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = response.json()
        assert isinstance(response_data, dict)

        for status, quantity in response_data.items():
            assert isinstance(status, str)
            assert isinstance(quantity, int)
            assert quantity >= 0

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API выдает 200 вместо ожидаемого 401 или 403",
        strict=True
    )
    @allure.title("Get inventory with not valid api key")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_get_inventory_with_not_valid_api_key(self, store_client: StoreClient):
        """
        STORE-014
        Получение инвентаря с не валидным api key.
        """
        response = store_client.get_inventory_api(key="invalid-api-key")

        assert response.status_code in (
            HTTPStatus.UNAUTHORIZED,
            HTTPStatus.FORBIDDEN
        )

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.contract
    @pytest.mark.xfail(
        reason="API выдает 200 вместо ожидаемого 401 или 403",
        strict=True
    )
    @allure.title("Get inventory with empty api key")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_get_inventory_with_empty_api_key(self, store_client: StoreClient):
        """
        STORE-015
        Получение инвентаря с пустым api key.
        """
        response = store_client.get_inventory_api(key="")

        assert response.status_code in (
            HTTPStatus.UNAUTHORIZED,
            HTTPStatus.FORBIDDEN
        )






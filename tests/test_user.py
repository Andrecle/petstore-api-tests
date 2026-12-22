import pytest
import uuid
import allure
from tools.allure.tags import AllureTag
from tools.allure.labels import AllureStory,AllureEpic,AllureFeature
from allure_commons.types import Severity
from http import HTTPStatus
from clients.user.user_schema import UserCreateResponseSchema, UserCreateRequestSchema, UserResponseSchema, UserUpdateRequestSchema
from clients.user.user_client import UserClient
from tools.assertions.base import assert_status_code
from tools.assertions.user import assert_create_user_response, assert_user_data, assert_user_data_only_username
from tools.routes import APIRoutes

@allure.epic(AllureEpic.PETSTORE)
@allure.feature(AllureFeature.USERS)
class TestUser:
    @pytest.mark.contract
    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @allure.title("Create user")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.CONTRACT, AllureTag.SMOKE, AllureTag.REGRESSION, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_create_user_valid(self, user_client: UserClient):
        """
        USER_001
        Проверка создания пользователя со всеми данными
        """
        request = UserCreateRequestSchema()
        response = user_client.create_user_api(request)
        assert_status_code(response.status_code, HTTPStatus.OK)
        response_data = UserCreateResponseSchema.model_validate_json(response.text)

        assert_create_user_response(response_data)

        response_get_user = user_client.get_user_api(request.username)
        assert_status_code(response_get_user.status_code, HTTPStatus.OK)
        response_get_user_data = UserResponseSchema.model_validate_json(response_get_user.text)

        assert_user_data(response_get_user_data, request)


    @pytest.mark.functional
    @pytest.mark.positive
    @allure.title("Create user with only username")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_create_user_valid_minimum(self, user_client: UserClient):
        """
        USER_002
        Проверка создания пользователя только с username
        """
        request = UserCreateRequestSchema(id=None,firstName=None,lastName=None,email=None,password=None, phone=None, userStatus=None)
        response = user_client.create_user_api(request)
        assert_status_code(response.status_code, HTTPStatus.OK)
        response_data = UserCreateResponseSchema.model_validate_json(response.text)

        assert_create_user_response(response_data)

        response_get_user = user_client.get_user_api(request.username)
        assert_status_code(response_get_user.status_code, HTTPStatus.OK)
        response_get_user_data = UserResponseSchema.model_validate_json(response_get_user.text)

        assert_user_data_only_username(response_get_user_data, request)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API принимает создание пользователя без username",
        strict=True
    )
    @allure.title("Create user without username")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_user_without_username(self, user_client: UserClient):
        """
        USER_003
        Проверка создания пользователя без username.
        """
        request = UserCreateRequestSchema(username=None)
        response = user_client.create_user_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)


    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.boundary
    @pytest.mark.xfail(
        reason="API принимает создание пользователя с пустым username",
        strict=True
    )
    @allure.title("Create user with empty username")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.BOUNDARY, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_create_user_with_empty_username(self, user_client: UserClient):
        """
        USER_004
        Проверка создания пользователя с пустым username
        """
        request = UserCreateRequestSchema(username="")
        response = user_client.create_user_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)


    @pytest.mark.functional
    @pytest.mark.boundary
    @allure.title("Create user with username 256 simbols")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.BOUNDARY, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.MINOR)
    def test_create_user_with_username_256_simbols(self, user_client: UserClient):
        """
        USER_005
        Проверка создания пользователя, когда username состоит из 256 символов
        """
        user_name = "user_a8f9k2m4p7x1q9w3e5r6t8y2u4i7o9p1a3s5d7f9g2h4j6k8l1z3x5c7v9b2n4m6q8w1e3r5t7y9u2i4o6p8a1s3d5f7g9h2j4k6l8z1x3c5v7b9n2m4q6w8e1r3t5y7u9i2o4p6a8s1d3f5g7h9j2k4l6z8x1c3v5b7n9m2q4w6e8r1t3y5u7i9o2p4a6s8d1f3g5h7j9k2l4z6x8c1v3b5n7m9q2w4e6r8t1y3u5i7o9p2a4s6d8f1g3h5j7k9"

        request = UserCreateRequestSchema(id=None,username=user_name,lastName=None,email=None,password=None, phone=None, userStatus=None)
        response = user_client.create_user_api(request)
        assert_status_code(response.status_code, HTTPStatus.OK)
        response_data = UserCreateResponseSchema.model_validate_json(response.text)

        assert_create_user_response(response_data)

        response_get_user = user_client.get_user_api(request.username)
        assert_status_code(response_get_user.status_code, HTTPStatus.OK)
        response_get_user_data = UserResponseSchema.model_validate_json(response_get_user.text)

        assert_user_data_only_username(response_get_user_data, request)

    @pytest.mark.functional
    @pytest.mark.boundary
    @pytest.mark.negative
    @allure.title("Create user with username is only digits")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.BOUNDARY, AllureTag.NEGATIVE, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.MINOR)
    def test_create_user_with_username_is_only_digits(self, user_client: UserClient):
        """
        USER_006
        Проверка создания пользователя, где username состоит только из цифр.
        """

        request = UserCreateRequestSchema(id=None,username="1234567899821",lastName=None,email=None,password=None, phone=None, userStatus=None)
        response = user_client.create_user_api(request)
        assert_status_code(response.status_code, HTTPStatus.OK)
        response_data = UserCreateResponseSchema.model_validate_json(response.text)

        assert_create_user_response(response_data)

        response_get_user = user_client.get_user_api(request.username)
        assert_status_code(response_get_user.status_code, HTTPStatus.OK)
        response_get_user_data = UserResponseSchema.model_validate_json(response_get_user.text)

        assert_user_data_only_username(response_get_user_data, request)

    @pytest.mark.functional
    @pytest.mark.contract
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API возвращает 500 вместо 4хх, cервер возвращает внутреннюю ошибку при некорректном JSON",
        strict=True
    )
    @allure.title("Create user with broken json")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.CONTRACT, AllureTag.NEGATIVE, AllureTag.CREATE_ENTITY)
    @allure.story(AllureStory.CREATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_create_user_with_invalid_json(self, user_client: UserClient):
        """
        USER_007
        Проверка создания пользователя с некорректным JSON Body.
        """

        invalid_json = '{"username": "1234567899821},'

        response = user_client.post(
            "/user",
            content=invalid_json,
            headers={"Content-Type": "application/json"}
        )
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)


    @pytest.mark.functional
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.regression
    @allure.title("Get existing user")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.SMOKE, AllureTag.POSITIVE, AllureTag.REGRESSION,AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_get_existing_user(self,user_client: UserClient,function_user: UserCreateRequestSchema):
        """
        USER-008
        Получение существующего пользователя.
        """

        response = user_client.get_user_api(function_user.username)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = UserResponseSchema.model_validate_json(response.text)

        assert_user_data(response_data, function_user)


    @pytest.mark.functional
    @pytest.mark.negative
    @allure.title("Get non-existing user")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_get_existing_user_invalid_username(self,user_client: UserClient):
        """
        USER-009
        Получение не существующего пользователя.
        """

        response = user_client.get_user_api(username="invalid_username_true")

        assert_status_code(response.status_code, HTTPStatus.NOT_FOUND)

    @pytest.mark.functional
    @pytest.mark.negative
    @allure.title("Get existing user with encoded username")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_get_user_with_encoded_username(self, user_client: UserClient):
        """
        USER-010
        Получение пользователя с URL-кодированным username.
        """

        username = "test user"

        request = UserCreateRequestSchema(username=username)

        response_create = user_client.create_user_api(request)
        assert_status_code(response_create.status_code, HTTPStatus.OK)

        response = user_client.get_user_api(username="test%20user")

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = UserResponseSchema.model_validate_json(response.text)

        assert response_data.username == username

    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @allure.title("Update user")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.SMOKE, AllureTag.REGRESSION, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_update_user_valid(self,user_client: UserClient,function_user: UserCreateRequestSchema):
        """
        USER-011
        Обновление существующего пользователя.
        """
        response_get = user_client.get_user_api(function_user.username)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        user_data = UserResponseSchema.model_validate_json(response_get.text)

        update_request = UserUpdateRequestSchema(
            id=user_data.id,
            username=function_user.username,
            first_name="Updated",
            last_name="Petrov",
            email="updated@mail.ru",
            password="Pass123",
            phone="123456789",
            user_status=1
        )

        response = user_client.put_user_api(
            function_user.username,
            update_request
        )
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = user_client.get_user_api(function_user.username)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response_data = UserResponseSchema.model_validate_json(response_get.text)
        assert_user_data(response_data, update_request)


    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API возвращает 200 вместо 404, хотя изначально перед put идет проверка что пользователь не существует. API не должно давать 200",
        strict=True
    )
    @allure.title("Update non-existing user")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_update_none_user(self,user_client: UserClient,function_user: UserCreateRequestSchema):
        """
        USER-012
        Обновление не существующего пользователя.
        """
        username = f"nonexistent_{uuid.uuid4().hex[:8]}"

        response = user_client.get_user_api(username)

        assert_status_code(response.status_code, HTTPStatus.NOT_FOUND)

        update_request = UserUpdateRequestSchema(
            id=123456,
            username=username,
            first_name="Updated",
            last_name="Petrov",
            email="updated@mail.ru",
            password="Pass123",
            phone="123456789",
            user_status=1
        )

        response = user_client.put_user_api(
            function_user.username,
            update_request
        )
        assert_status_code(response.status_code, HTTPStatus.NOT_FOUND)


    @pytest.mark.functional
    @pytest.mark.positive
    @allure.title("Update user only email")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.UPDATE_ENTITY)
    @allure.story(AllureStory.UPDATE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_update_user_only_email(self,user_client: UserClient,function_user: UserCreateRequestSchema):
        """
        USER-013
        Обновление только email существующего пользователя.
        """
        response_get = user_client.get_user_api(function_user.username)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        user_data = UserResponseSchema.model_validate_json(response_get.text)

        update_request = UserUpdateRequestSchema(
            id=user_data.id,
            username=user_data.username,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            email="updated_again@mail.ru",
            password=user_data.password,
            phone=user_data.phone,
            user_status=user_data.user_status
        )

        response = user_client.put_user_api(
            function_user.username,
            update_request
        )
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = user_client.get_user_api(function_user.username)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response_data = UserResponseSchema.model_validate_json(response_get.text)
        assert_user_data(response_data, update_request)


    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.integration
    @allure.title("Delete user")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.SMOKE, AllureTag.REGRESSION, AllureTag.INTEGRATION, AllureTag.DELETE_ENTITY)
    @allure.story(AllureStory.DELETE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_delete_user_valid(self,user_client: UserClient,function_user: UserCreateRequestSchema):
        """
        USER-014
        Удаление существующего пользователя.
        """
        response_get = user_client.get_user_api(function_user.username)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        response = user_client.delete_user_api(function_user.username)
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_get = user_client.get_user_api(function_user.username)
        assert_status_code(response_get.status_code, HTTPStatus.NOT_FOUND)

    @pytest.mark.functional
    @pytest.mark.negative
    @allure.title("Delete non-existing user")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.DELETE_ENTITY)
    @allure.story(AllureStory.DELETE_ENTITY)
    @allure.severity(Severity.NORMAL)
    def test_delete_user_not_valid(self,user_client: UserClient,function_user: UserCreateRequestSchema):
        """
        USER-015
        Удаление не существующего пользователя.
        Тесты USER-016-019 находятся в test_authentication.py
        """
        username = f"nonexistent_{uuid.uuid4().hex[:8]}"

        response = user_client.delete_user_api(username)
        assert_status_code(response.status_code, HTTPStatus.NOT_FOUND)


    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.integration
    @allure.title("Create users with list")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.INTEGRATION, AllureTag.CREATE_ENTITIES)
    @allure.story(AllureStory.CREATE_ENTITIES)
    @allure.severity(Severity.CRITICAL)
    def test_create_users_with_list(
            self,
            user_client: UserClient
    ):
        """
        USER-020
        Создание двух пользователей через list.
        """
        users = [
            UserCreateRequestSchema(),
            UserCreateRequestSchema()
        ]

        response = user_client.create_user_with_list_api(users)
        assert_status_code(response.status_code, HTTPStatus.OK)

        for user in users:
            response_get = user_client.get_user_api(user.username)
            assert_status_code(response_get.status_code, HTTPStatus.OK)

            response_data = UserResponseSchema.model_validate_json(
                response_get.text
            )

            assert_user_data(response_data, user)


    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.integration
    @allure.title("Create users with array")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.INTEGRATION, AllureTag.CREATE_ENTITIES)
    @allure.story(AllureStory.CREATE_ENTITIES)
    @allure.severity(Severity.CRITICAL)
    def test_create_users_with_array(
            self,
            user_client: UserClient
    ):
        """
        USER-021
        Создание двух пользователей через array.
        """
        users = [
            UserCreateRequestSchema(),
            UserCreateRequestSchema()
        ]

        response = user_client.create_user_with_list_api(users)
        assert_status_code(response.status_code, HTTPStatus.OK)

        for user in users:
            response_get = user_client.get_user_api(user.username)
            assert_status_code(response_get.status_code, HTTPStatus.OK)

            response_data = UserResponseSchema.model_validate_json(
                response_get.text
            )

            assert_user_data(response_data, user)


    @pytest.mark.functional
    @pytest.mark.boundary
    @pytest.mark.negative
    @allure.title("Create users with empty array")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.BOUNDARY, AllureTag.CREATE_ENTITIES)
    @allure.story(AllureStory.CREATE_ENTITIES)
    @allure.severity(Severity.NORMAL)
    def test_create_users_with_empty_array(self, user_client: UserClient):
        """
        USER-022
        Массовое создание пользователей с пустым массивом.
        """

        response = user_client.create_user_with_array_api([])

        assert_status_code(response.status_code, HTTPStatus.OK)

    @pytest.mark.functional
    @pytest.mark.contract
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API возвращает 500 вместо 4хх, cервер возвращает внутреннюю ошибку при некорректном id пользователя",
        strict=True
    )
    @allure.title("Create users with list and not valid username")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.CONTRACT, AllureTag.CREATE_ENTITIES)
    @allure.story(AllureStory.CREATE_ENTITIES)
    @allure.severity(Severity.NORMAL)
    def test_create_users_with_not_valid_username(self, user_client: UserClient):
        """
        USER-023
        Массовое создание пользователей с некоректным id - str, вместо int.
        """
        users = [
            {
                "id": 900215,
                "username": "valid_user"
            },
            {
                "id": "abc",
                "username": "invalid_user"
            }
        ]
        response = user_client.post(
            APIRoutes.USER_CREATE_LIST,
            json=users
        )
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)
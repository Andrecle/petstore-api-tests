import pytest
import uuid
import allure

from http import HTTPStatus
from clients.authentication.authentication_schema import LoginRequestQuerySchema, LoginResponseSchema, LogoutResponseSchema
from clients.authentication.authentication_client import AuthenticationClient
from clients.user.user_schema import UserCreateRequestSchema
from clients.user.user_client import UserClient
from tools.allure.tags import AllureTag
from allure_commons.types import Severity
from tools.allure.labels import AllureEpic, AllureStory, AllureFeature
from tools.assertions.base import assert_status_code
from tools.assertions.authencication import assert_login_response, assert_logout_response

@allure.tag(AllureTag.USERS)
@allure.epic(AllureEpic.PETSTORE)
@allure.feature(AllureFeature.USERS)
class TestAuthentication:
    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @allure.title("Login with correct username and password")
    @allure.tag(AllureTag.REGRESSION, AllureTag.POSITIVE, AllureTag.SMOKE, AllureTag.FUNCTIONAL, AllureTag.VALIDATE_ENTITY)
    @allure.story(AllureStory.VALIDATE_ENTITY)
    @allure.severity(Severity.BLOCKER)
    def test_login(self, authentication_client: AuthenticationClient):
        """
        USER-016
        Авторизация с корректными учётными данными.
        """
        request = LoginRequestQuerySchema()
        response = authentication_client.login_api(request)
        assert_status_code(response.status_code, HTTPStatus.OK)
        response_data = LoginResponseSchema.model_validate_json(response.text)

        assert_login_response(response_data)

    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API возвращает 200 вместо 400, с невалидным паролем, пользователь логинится с любым паролем",
        strict=True
    )
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.VALIDATE_ENTITY)
    @allure.story(AllureStory.VALIDATE_ENTITY)
    @allure.title("Login with incorrect password")
    @allure.severity(Severity.BLOCKER)
    def test_login_not_valid_password(self, authentication_client: AuthenticationClient, function_user: UserCreateRequestSchema, user_client: UserClient):
        """
        USER-017
        Авторизация с не корректным паролем.
        """
        response_get = user_client.get_user_api(function_user.username)
        assert_status_code(response_get.status_code, HTTPStatus.OK)

        request = LoginRequestQuerySchema(
            username=function_user.username,
            password="not valid pass"
        )
        response = authentication_client.login_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)


    @pytest.mark.functional
    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="API возвращает 200 вместо 400, с невалидным паролем, пользователь логинится с любым username",
        strict=True
    )
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.NEGATIVE, AllureTag.VALIDATE_ENTITY)
    @allure.story(AllureStory.VALIDATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    @allure.title("Login with incorrect username and password")
    def test_login_not_valid_username(self, authentication_client: AuthenticationClient, function_user: UserCreateRequestSchema, user_client: UserClient):
        """
        USER-018
        Авторизация с не корректным username.
        """
        username = f"nonexistent_{uuid.uuid4().hex[:8]}"

        request = LoginRequestQuerySchema(
            username=username,

        )
        response = authentication_client.login_api(request)
        assert_status_code(response.status_code, HTTPStatus.BAD_REQUEST)


    @pytest.mark.functional
    @pytest.mark.positive
    @pytest.mark.smoke
    @pytest.mark.regression
    @allure.title("Logout")
    @allure.tag(AllureTag.FUNCTIONAL, AllureTag.POSITIVE, AllureTag.SMOKE, AllureTag.REGRESSION)
    @allure.story(AllureStory.VALIDATE_ENTITY)
    @allure.severity(Severity.CRITICAL)
    def test_logout(self, authentication_client: AuthenticationClient):
        """
        USER-019
        Выход из системы.
        """
        response = authentication_client.logout_api()
        assert_status_code(response.status_code, HTTPStatus.OK)
        logout_response = LogoutResponseSchema.model_validate_json(response.text)

        assert_logout_response(logout_response)


from httpx import Response
import allure
from clients.api_client import APIClient
from clients.authentication.authentication_schema import LoginRequestQuerySchema
from clients.public_http_builder import get_public_http_client
from tools.routes import APIRoutes

class AuthenticationClient(APIClient):
    """
    Клиент для работы с /api/v1/authentication
    """

    @allure.step("Authenticate user")
    def login_api(self, query: LoginRequestQuerySchema) -> Response:
        """
        Метод выполняет аутентификацию пользователя.

        :param query: Словарь с username и password.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(APIRoutes.USER_LOGIN, params=query.model_dump(by_alias=True))

    @allure.step("Logout")
    def logout_api(self):
        """
        Метод выполняет logout пользователя.

        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(APIRoutes.USER_LOGOUT)


def get_authentication_client() -> AuthenticationClient:
    """
    Функция создаёт экземпляр AuthenticationClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию AuthenticationClient.
    """
    return AuthenticationClient(client=get_public_http_client())
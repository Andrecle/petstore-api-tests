import httpx
from httpx import Response
import allure
from clients.api_client import APIClient
from clients.user.user_schema import UserCreateRequestSchema, UserUpdateRequestSchema
from clients.public_http_builder import get_public_http_client
from tools.routes import APIRoutes

class UserClient(APIClient):
    """
    Клиент для работы с /user
    """

    @allure.step("Create user")
    def create_user_api(self, request: UserCreateRequestSchema) -> Response:
        """
        Метод выполняет создание пользователя

        :param request: Словарь с id, username, firstName, lastName, email, password, phone, userStatus.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(APIRoutes.USER, json=request.model_dump(by_alias=True))

    @allure.step("Create users with array {users}")
    def create_user_with_array_api(self, users: list[UserCreateRequestSchema]) -> Response:
        """
        Метод выполняет создание нескольких пользователей через массив.

        :param users: Список пользователей для создания.
        :return: Ответ от сервера в виде объекта httpx.Response.
        """
        return self.post(
            f"{APIRoutes.USER_CREATE_ARRAY}",
            json=[user.model_dump(by_alias=True) for user in users]
        )

    @allure.step("Create users with list {users}")
    def create_user_with_list_api(self, users: list[UserCreateRequestSchema]) -> Response:
        """
        Метод выполняет создание нескольких пользователей через массив.

        :param users: Список пользователей для создания.
        :return: Ответ от сервера в виде объекта httpx.Response.
        """
        return self.post(
            f"{APIRoutes.USER_CREATE_LIST}",
            json=[user.model_dump(by_alias=True) for user in users]
        )

    @allure.step("Get user by username {username}")
    def get_user_api(self, username: str) -> Response:
        """
        Метод выполняет получение пользователя

        :param username: имя пользователя
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        url = httpx.URL(f"{APIRoutes.USER}/{username}")
        return self.get(url)

    @allure.step("Update [PUT] user data by username {username}")
    def put_user_api(self, username: str, request: UserUpdateRequestSchema) -> Response:
        """
        Метод выполняет обновление пользователя

        :param username: имя пользователя
               request: Словарь с id, username, firstName, lastName, email, password, phone, userStatus
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.put(f"{APIRoutes.USER}/{username}", json=request.model_dump(by_alias=True))

    @allure.step("Delete user by username {username}")
    def delete_user_api(self,username: str) -> Response:
        """
        Метод выполняет удаление пользователя

        :param username: имя пользователя
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(f"{APIRoutes.USER}/{username}")


def get_user_client() -> UserClient:
    """
    Функция создаёт экземпляр UserClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию UserClient.
    """
    return UserClient(client=get_public_http_client())
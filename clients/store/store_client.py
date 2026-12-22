import allure
from httpx import Response

from clients.api_client import APIClient
from clients.store.store_schema import StoreOrderRequestSchema
from clients.public_http_builder import get_public_http_client
from tools.routes import APIRoutes
from config import settings

class StoreClient(APIClient):
    """
    Клиент для работы с /store
    """

    @allure.step("Create order")
    def place_order_api(self, request: StoreOrderRequestSchema) -> Response:
        """
        Метод выполняет создание заказа

        :param request: Словарь с id, petId, quantity, shipDate, status, complete.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(APIRoutes.STORE, json=request.model_dump(by_alias=True, mode="json"))

    @allure.step("Get inventory with API-key")
    def get_inventory_api(self, key: str = settings.http_client.api_key) -> Response:
        """
        Метод выполняет получение инвентаря

        :param api_key, по умолчанию берется из settings
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(APIRoutes.STORE_INVENTORY, headers={"api_key": key})

    @allure.step("Get order by order id {order_id}")
    def get_order_api(self, order_id: int) -> Response:
        """
        Метод выполняет получение заказа по id

        :param request: order_id заказа
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(f"{APIRoutes.STORE}/{order_id}")

    @allure.step("Delete order by order id {order_id}")
    def delete_order_api(self, order_id: int) -> Response:
        """
        Метод выполняет удаление заказа по id

        :param request: order_id заказа
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(f"{APIRoutes.STORE}/{order_id}")

def get_store_client() -> StoreClient:
    """
    Функция создаёт экземпляр StoreClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию StoreClient.
    """
    return StoreClient(client=get_public_http_client())
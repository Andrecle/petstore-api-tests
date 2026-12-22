import allure
from httpx import Response

from clients.api_client import APIClient
from clients.pet.pet_schema import PetCreateRequestSchema, PetUpdateResponseSchema
from clients.private_http_builder import get_private_http_client
from tools.routes import APIRoutes

class PetClient(APIClient):
    """
    Клиент для работы с /pet
    """

    @allure.step("Upload [POST] pet image")
    def upload_pet_image_api(
            self,
            pet_id: int,
            image_path: str,
            additional_metadata: str
    ) -> Response:
        """
        Метод выполняет загрузку изображения питомца по ID.

        :param pet_id: ID питомца.
        :param image_path: Путь к файлу изображения.
        :param additional_metadata: Дополнительные метаданные изображения.
        :return: Ответ от сервера в виде объекта httpx.Response.
        """
        with open(image_path, "rb") as image:
            return self.post(
                f"{APIRoutes.PET}/{pet_id}/uploadImage",
                data={"additionalMetadata": additional_metadata},
                files={"file": image}
            )

    @allure.step("Upload pet image without file [For test]")
    def upload_pet_image_without_file_api(
            self,
            pet_id: int,
            additional_metadata: str
    ) -> Response:
        """
        Метод выполняет запрос на загрузку изображения без файла.

        :param pet_id: ID питомца.
        :param additional_metadata: Дополнительные метаданные.
        :return: Ответ от сервера.
        """
        return self.post(
            f"{APIRoutes.PET}/{pet_id}/uploadImage",
            data={"additionalMetadata": additional_metadata}
        )

    @allure.step("Create pet")
    def create_pet_api(self, request: PetCreateRequestSchema) -> Response:
        """
        Метод выполняет создание pet

        :param request: Словарь с id, category:{id,name}, name, photoUrls: [], tags: [{id,name}], status.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(APIRoutes.PET, json=request.model_dump(by_alias=True, mode="json"))

    @allure.step("Get pet by pet id {pet_id}")
    def get_pet_api(self, pet_id: int) -> Response:
        """
        Метод выполняет получение питомца

        :param id питомца
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(f"{APIRoutes.PET}/{pet_id}")

    @allure.step("Get pets by status = {pet_status}")
    def get_pet_by_status_api(self, pet_status: str) -> Response:
        """
        Метод выполняет получение списка питомцев с запрашиваемым статусом или несколькими статусами

        :param status питомца (available, pending, sold) или список статусов
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        if isinstance(pet_status, list):
            params = [("status", status.value) for status in pet_status]
        else:
            params = {"status": pet_status.value}

        return self.get(
            APIRoutes.PET_FIND_BY_STATUS,
            params=params
        )

    @allure.step("Update [PUT] pet")
    def put_pet_api(self, request: PetUpdateResponseSchema) -> Response:
        """
        Метод выполняет обновление pet

        :param request: Словарь с id, category:{id,name}, name, photoUrls: [], tags: [{id,name}], status.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.put(f"{APIRoutes.PET}", json=request.model_dump(by_alias=True, mode="json"))

    @allure.step("Delete pet by pet id {pet_id}")
    def delete_pet_api(self,pet_id: int) -> Response:
        """
        Метод выполняет удаление питомца по id

        :param pet_id: id питомца
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(f"{APIRoutes.PET}/{pet_id}")

    @allure.step("Update [POST] pet name/status by id {pet_id}")
    def update_pet_by_id_api(
            self,
            pet_id: int,
            name: str,
            status: str
    ) -> Response:
        """
        Метод выполняет обновление имени и статуса питомца по ID.

        :param pet_id: ID питомца.
        :param name: Новое имя питомца.
        :param status: Новый статус питомца.
        :return: Ответ от сервера в виде объекта httpx.Response.
        """
        return self.post(
            f"{APIRoutes.PET}/{pet_id}",
            data={
                "name": name,
                "status": status
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )

def get_pet_client(use_oauth: bool = False) -> PetClient:
    """
    Создаёт экземпляр PetClient.

    :param use_oauth: Использовать OAuth2 авторизацию.
    :return: Готовый к использованию PetClient.
    """
    return PetClient(
        client=get_private_http_client(use_oauth=use_oauth)
    )
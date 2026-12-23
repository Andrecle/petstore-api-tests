import pytest


from clients.authentication.authentication_client import AuthenticationClient, get_authentication_client
from clients.store.store_client import StoreClient, get_store_client
from clients.user.user_client import UserClient, get_user_client
from clients.user.user_schema import UserCreateRequestSchema
from clients.store.store_schema import StoreOrderRequestSchema
from clients.pet.pet_client import PetClient, get_pet_client
from clients.pet.pet_schema import PetCreateRequestSchema
from tools.allure.environment import create_allure_environment_file
from scripts.send_allure_results import send_allure_results


def pytest_sessionfinish(session, exitstatus):
    try:
        send_allure_results()
    except Exception as error:
        print(f"\nНе удалось отправить Allure результаты: {error}")

@pytest.fixture(scope='session', autouse=True)
def save_allure_environment_file():
    """Запуск для формирования файла отчета allure."""
    yield
    create_allure_environment_file()

class UserFixture:
    """Простой контейнер с тестовыми данными пользователя."""

    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password


@pytest.fixture
def function_user(user_client: UserClient) -> UserCreateRequestSchema:
    """Создаёт пользователя для теста."""

    request = UserCreateRequestSchema()

    response = user_client.create_user_api(request)
    assert response.status_code == 200

    response_get = user_client.get_user_api(request.username)
    assert response_get.status_code == 200

    yield request

    response_get = user_client.get_user_api(request.username)

    if response_get.status_code == 200:
        response_delete = user_client.delete_user_api(request.username)
        assert response_delete.status_code == 200

@pytest.fixture
def function_store(store_client: StoreClient) -> StoreOrderRequestSchema:
    """Создаёт заказ для теста."""

    request = StoreOrderRequestSchema()

    response = store_client.place_order_api(request)
    assert response.status_code == 200

    order_id = response.json()["id"]
    request.id = order_id

    response_get = store_client.get_order_api(order_id)
    assert response_get.status_code == 200

    yield request

    response_get = store_client.get_order_api(order_id)

    if response_get.status_code == 200:
        response_delete = store_client.delete_order_api(order_id)
        assert response_delete.status_code == 200

@pytest.fixture
def function_pet(pet_client: PetClient) -> PetCreateRequestSchema:
    """Создаёт питомца для теста."""

    request = PetCreateRequestSchema()

    response = pet_client.create_pet_api(request)
    assert response.status_code == 200

    pet_id = response.json()["id"]
    request.id = pet_id

    response_get = pet_client.get_pet_api(pet_id)
    assert response_get.status_code == 200

    yield request

    response_get = pet_client.get_pet_api(pet_id)

    if response_get.status_code == 200:
        response_delete = pet_client.delete_pet_api(pet_id)
        assert response_delete.status_code == 200

@pytest.fixture
def authentication_client() -> AuthenticationClient:
    """Фикстура создаёт экземпляр клиента аутентификации."""
    return get_authentication_client()

@pytest.fixture
def user_client() -> UserClient:
    """Фикстура создает экземпляр клиента user"""
    return get_user_client()

@pytest.fixture
def store_client() -> StoreClient:
    """Фикстура создает экземпляр клиента store"""
    return get_store_client()

@pytest.fixture
def pet_client():
    """Фикстура создает экземпляр клиента pet без OAuth авторизации"""
    return get_pet_client(use_oauth=False)


@pytest.fixture
def pet_client_oauth():
    """Фикстура создает экземпляр клиента pet c OAuth авторизации"""
    return get_pet_client(use_oauth=True)
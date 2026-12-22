import httpx

from config import settings
from clients.event_hooks import curl_event_hook, log_request_event_hook, log_response_event_hook

def get_private_http_client(use_oauth: bool = False) -> httpx.Client:
    """
    Создаёт HTTP-клиент с возможностью OAuth2 авторизации.

    :param use_oauth: Использовать OAuth2 авторизацию.
    :return: Настроенный HTTP-клиент.
    """

    headers = {}

    if use_oauth:
        headers["Authorization"] = f"Bearer {settings.http_client.oauth_token}"

    return httpx.Client(
        timeout=settings.http_client.timeout,
        base_url=settings.http_client.client_url,
        headers=headers,
        event_hooks={
            "request": [curl_event_hook, log_request_event_hook],  # Логируем исходящие HTTP-запросы
            "response": [log_response_event_hook]  # Логируем полученные HTTP-ответы
        }
    )
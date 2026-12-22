import allure
from clients.authentication.authentication_schema import LoginResponseSchema, LogoutResponseSchema
from tools.logger import get_logger

logger = get_logger("AUTHENTICATION_ASSERTIONS")

@allure.step("Check that response login is correct")
def assert_login_response(response: LoginResponseSchema) -> None:
    logger.info("Check login user response")

    assert response.code == 200, (
        f"Expected code 200, got {response.code}"
    )

    assert response.type == "unknown", (
        f"Expected type 'unknown', got '{response.type}'"
    )
    assert response.message.startswith("logged in user session:"), (
        f"Unexpected login message: {response.message}"
    )

@allure.step("Check that response logout is correct")
def assert_logout_response(response: LogoutResponseSchema) -> None:
    logger.info("Check logout user response")
    assert response.code == 200, (
        f"Expected code 200, got {response.code}"
    )

    assert response.type == "unknown", (
        f"Expected type 'unknown', got '{response.type}'"
    )
    assert response.message == "ok", (
        f"Expected message 'ok', got '{response.message}'"
    )
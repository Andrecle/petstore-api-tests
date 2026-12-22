import allure
from clients.user.user_schema import UserCreateResponseSchema, UserSchema, UserCreateRequestSchema
from tools.logger import get_logger

logger = get_logger("USER_ASSERTIONS")

@allure.step("Check for correct response and text")
def assert_create_user_response(response: UserCreateResponseSchema) -> None:
    logger.info("Check create user response")
    assert response.code == 200, (
        f"Expected code 200, got {response.code}"
    )

    assert response.type == "unknown", (
        f"Expected type 'unknown', got '{response.type}'"
    )
#k
@allure.step("Verify user data")
def assert_user_data(actual: UserSchema, expected: UserCreateRequestSchema) -> None:
    logger.info("Check user data")
    assert actual.username == expected.username
    assert actual.first_name == expected.first_name
    assert actual.last_name == expected.last_name
    assert actual.email == expected.email
    assert actual.password == expected.password
    assert actual.phone == expected.phone
    assert actual.user_status == expected.user_status

@allure.step("Verify user data only username")
def assert_user_data_only_username(actual: UserSchema, expected: UserCreateRequestSchema) -> None:
    logger.info("Check user data only username")
    assert actual.username == expected.username
import allure
from clients.pet.pet_schema import PetCreateRequestSchema, PetCreateResponseSchema
from tools.logger import get_logger

logger = get_logger("PET_ASSERTIONS")

@allure.step("Verify pet data")
def assert_pet_data(actual: PetCreateResponseSchema,expected: PetCreateRequestSchema) -> None:
    logger.info("Check pet data")

    if expected.category is not None:
        assert actual.category == expected.category

    if expected.name is not None:
        assert actual.name == expected.name

    if expected.photo_urls is not None:
        assert actual.photo_urls == expected.photo_urls

    if expected.tags is not None:
        assert actual.tags == expected.tags

    if expected.status is not None:
        assert actual.status == expected.status
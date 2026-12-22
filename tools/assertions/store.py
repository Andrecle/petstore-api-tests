import allure
from clients.store.store_schema import StoreOrderRequestSchema, StoreSchema
from tools.logger import get_logger

logger = get_logger("STORE_ASSERTIONS")

@allure.step("Verify store order data")
def assert_store_data(actual: StoreSchema, expected: StoreOrderRequestSchema) -> None:
    logger.info("Check store order data")
    assert actual.pet_id == expected.pet_id
    assert actual.quantity == expected.quantity
    assert actual.ship_date == expected.ship_date
    assert actual.status.value == expected.status
    assert actual.complete == expected.complete

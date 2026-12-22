import allure
from clients.store.store_schema import StoreOrderRequestSchema, StoreSchema
from tools.logger import get_logger

logger = get_logger("STORE_ASSERTIONS")

@allure.step("Verify store order data")
def assert_store_data(actual: StoreSchema, expected: StoreOrderRequestSchema) -> None:
    print(f"Actual ship_date: {actual.ship_date!r}")
    print(f"Expected ship_date: {expected.ship_date!r}")
    print(f"Actual type: {type(actual.ship_date)}")
    print(f"Expected type: {type(expected.ship_date)}")
    logger.info("Check store order data")
    assert actual.pet_id == expected.pet_id
    assert actual.quantity == expected.quantity
    assert actual.ship_date == expected.ship_date
    assert actual.status.value == expected.status
    assert actual.complete == expected.complete

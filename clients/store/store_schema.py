
from tools.fakers import fake
from pydantic import BaseModel, ConfigDict, Field
from enum import StrEnum
from datetime import datetime


class OrderStatus(StrEnum):
    PLACED = "placed"
    APPROVED = "approved"
    DELIVERED = "delivered"
    BAD_STATUS_FOR_TEST = "dadasdad"

class StoreOrderRequestSchema(BaseModel):
    """
    Описание структуры запроса на создание заказа.
    """
    model_config = ConfigDict(populate_by_name=True)

    id: int | None = Field(default=0)
    pet_id: int | None = Field(default=0,alias="petId")
    quantity: int | None = Field(default=0)
    ship_date: datetime | None = Field(default_factory=fake.snip_date_fake,alias="shipDate")
    status: OrderStatus | None = OrderStatus.PLACED
    complete: bool | None = Field(default=True)


class StoreOrderResponseSchema(BaseModel):
    """
    Описание структуры ответа на создание заказа.
    """
    model_config = ConfigDict(populate_by_name=True)

    id: int | None
    pet_id: int | None = Field(default=None, alias="petId")
    quantity: int | None
    ship_date: datetime | None = Field(default=None, alias="shipDate")
    status: OrderStatus | None
    complete: bool | None

class StoreSchema(BaseModel):
    """
    Описание структуры заказа.
    """
    store_schema: StoreOrderRequestSchema
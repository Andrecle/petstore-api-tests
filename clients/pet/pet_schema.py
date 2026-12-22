from tools.fakers import fake
from enum import StrEnum
from pydantic import BaseModel, ConfigDict, Field,  RootModel


class PetStatus(StrEnum):
    AVAILABLE = "available"
    PENDING = "pending"
    SOLD = "sold"
    BAD_STATUS_FOR_TEST = "dadasdad"

class PetUploadImageResponse(BaseModel):
    """
    Описание структуры ответа на загрузку изображения для pet.
    """
    model_config = ConfigDict(extra="allow")

    code: int
    type: str
    message: str


class PetCategorySchema(BaseModel):
    id: int | None = Field(default=0)
    name: str | None = Field(default_factory=fake.first_name)


class PetTagSchema(BaseModel):
    id: int | None= Field(default=0)
    name: str | None = Field(default_factory=fake.first_name)


class PetCreateRequestSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int | str | None = Field(default=0)
    category: PetCategorySchema | None = Field(default_factory=PetCategorySchema)
    name: str | None = Field(default_factory=fake.first_name)
    photo_urls: list[str] | None = Field(
        default_factory=lambda: [fake.image_url()],
        alias="photoUrls"
    )
    tags: list[PetTagSchema] | None = Field(
        default_factory=lambda: [PetTagSchema()]
    )
    status: PetStatus | None = PetStatus.AVAILABLE

class PetUpdateResponseSchema(PetCreateRequestSchema):
    pass

class PetSchema(BaseModel):
    # Поля одного питомца
    id: int
    category: PetCategorySchema | None = None
    name: str | None = None
    photo_urls: list[str] | None = Field(default=None, alias="photoUrls")
    tags: list[PetTagSchema] | None = None
    status: PetStatus | None = None


class PetFindByStatusResponseSchema(RootModel[list[PetSchema]]):
    pass

class PetFindByPetIdResponseSchema(PetCreateRequestSchema):
    pass

class PetCreateResponseSchema(PetCreateRequestSchema):
    pass

class GetPetResponseSchema(PetCreateRequestSchema):
    pass

class PetUpdateRequestSchema(PetCreateRequestSchema):
    pass

from tools.fakers import fake
from pydantic import BaseModel, ConfigDict, Field

class UserCreateRequestSchema(BaseModel):
    """
    Описание структуры запроса на создание пользователя.
    """
    model_config = ConfigDict(populate_by_name=True)

    id: int | None = Field(default=0)
    username: str | None = Field(default_factory=fake.username)
    first_name: str | None = Field(alias="firstName", default_factory=fake.first_name)
    last_name: str | None = Field(alias="lastName", default_factory=fake.last_name)
    email: str | None = Field(default_factory=fake.email)
    password: str | None = Field(default_factory=fake.password)
    phone: str | None = Field(default_factory=fake.phone_number)
    user_status: int | None = Field(alias="userStatus", default=0)

class UserCreateResponseSchema(BaseModel):
    """
    Описание структуры ответа на создание пользователя.
    """
    model_config = ConfigDict(extra="allow")

    code: int
    type: str
    message: str

class UserSchema(BaseModel):
    user_schema: UserCreateRequestSchema

class UserResponseSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int | None = None
    username: str | None = None
    first_name: str | None = Field(default=None,alias="firstName")
    last_name: str | None = Field(default=None,alias="lastName")
    email: str | None = None
    password: str | None = None
    phone: str | None = None
    user_status: int | None = Field(default=None, alias="userStatus")

class UserUpdateRequestSchema(UserCreateRequestSchema):
    pass

class ListUserSchema(BaseModel):
    user_list: list[UserCreateRequestSchema]

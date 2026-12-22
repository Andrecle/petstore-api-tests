from tools.fakers import fake
from pydantic import BaseModel, ConfigDict, Field

class LoginRequestQuerySchema(BaseModel):
    """
    Описание структуры запроса на логин пользователя.
    """
    username: str = Field(default_factory=fake.username)
    password: str = Field(default_factory=fake.password)

class LoginResponseSchema(BaseModel):
    """
    Описание структуры ответа на логин пользователя.
    """
    model_config = ConfigDict(extra="allow")

    code: int
    type: str
    message: str

class LogoutResponseSchema(BaseModel):
    """
    Описание структуры ответа на logout пользователя.
    """
    model_config = ConfigDict(extra="allow")

    code: int
    type: str
    message: str


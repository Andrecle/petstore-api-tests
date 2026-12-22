from enum import Enum


class AllureEpic(str, Enum):
    PETSTORE = "Petstore API"


class AllureFeature(str, Enum):
    PET = "Pet"
    STORE = "Store"
    USERS = "Users"

class AllureStory(str, Enum):
    LOGIN = "Login"

    GET_ENTITY = "Get entity"
    GET_ENTITIES = "Get entities"
    CREATE_ENTITY = "Create entity"
    UPDATE_ENTITY = "Update entity"
    DELETE_ENTITY = "Delete entity"
    VALIDATE_ENTITY = "Validate entity"
    UPLOAD_IMAGE = "Upload image"
    CREATE_ENTITIES = "Create entities"
from enum import Enum


class APIRoutes(str, Enum):
    PET = "/pet"
    PET_FIND_BY_STATUS = "/pet/findByStatus"
    STORE = "/store/order"
    STORE_INVENTORY = "/store/inventory"
    USER_CREATE_ARRAY = "/user/createWithArray"
    USER_CREATE_LIST = "/user/createWithList"
    USER_LOGIN = "/user/login"
    USER_LOGOUT = "/user/logout"
    USER = "/user"


    def __str__(self):
        return self.value
import allure
import requests

from config.headers import Headers
from services.users.endpoints import Endpoints
from services.users.payloads import Payload
from utils.helper import Helper
from services.users.models.model_user import UserResponse

class UserAPI(Helper):

    def __init__(self):
        self.payloads = Payload()
        self.headers = Headers()
        self.endpoints = Endpoints()

    @allure.step('Create user')
    def create_user(self) -> UserResponse:
        response = requests.post(
            url=self.endpoints.create_user,
            headers=self.headers.basic,
            json=self.payloads.create_user()
        )
        self.validate_response(response, UserResponse)
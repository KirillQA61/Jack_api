import allure
from config.base_test import BaseTest

@allure.epic("Users")
class TestLoginUser(BaseTest):

    @allure.title("Create user")
    def test_create_user(self):
        user = self.user_api.create_user()
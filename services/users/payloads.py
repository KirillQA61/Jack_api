from faker import Faker
faker = Faker()

class Payload:

    def create_user(self, email: str = faker.email(), full_name: str = faker.first_name()+" "+faker.last_name(), password: str = faker.password()):
        return {
        "email": email,
        "is_active": True,
        "is_superuser": False,
        "full_name": full_name,
        "password": password
        }


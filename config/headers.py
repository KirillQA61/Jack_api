import os

from dotenv import load_dotenv
load_dotenv()

class Headers:

    basic = {
    "accept": "application/json",
    "Authorization": f"Bearer {os.getenv('TOKEN')}"
    }

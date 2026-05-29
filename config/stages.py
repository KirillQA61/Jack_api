import os

stages = {
    "prod": "https://api.fast-api.senior-pomidorov.ru/api/v1",
    "tifa": "https://api.fast-api.senior-pomidorov123.ru/api/v1",
}

def get_stage():
    stage_key = os.getenv("STAGE")
    return stages[stage_key]

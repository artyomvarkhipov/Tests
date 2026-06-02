import os
import requests
from dotenv import load_dotenv

load_dotenv()
URL = 'https://cloud-api.yandex.net/v1/disk/resources'
TOKEN = os.getenv("YANDEX_TOKEN")


def create_folder(folder_name, TOKEN):
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'OAuth {TOKEN}'
    }
    params = {
        'path': folder_name
    }
    response = requests.put(URL, headers=headers, params=params)
    return response.status_code


create_folder("folder_name", TOKEN)

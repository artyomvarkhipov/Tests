import os
import pytest
import requests
from folder_in_yandex import create_folder
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("YANDEX_TOKEN")


# Положительный тест
def test_create_folder_success():
    folder_name = "Тестовая_Папка"
    status_code = create_folder(folder_name, TOKEN)
    assert status_code in [201, 409]

    headers = {'Authorization': f'OAuth {TOKEN}'}
    response = requests.get('https://cloud-api.yandex.net/v1/disk/resources', headers=headers,
                            params={'path': folder_name})
    assert response.status_code == 200


# Отрицательный тесты
@pytest.mark.parametrize(
    "folder_name, token_to_use, expected_status",
    [
        ("ПапкаДляТеста", "123", 401),
    ]
)
def test_create_folder_errors(folder_name, token_to_use, expected_status):
    status_code = create_folder(folder_name, token_to_use)
    assert status_code == expected_status

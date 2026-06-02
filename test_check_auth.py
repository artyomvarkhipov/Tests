import pytest

from check_auth import check_auth


@pytest.mark.parametrize(
    "login_input, password_input, expected_result",
    [
        ("admin", "password", "Добро пожаловать"),
        ("not_admin", "password", "Доступ ограничен"),
        ("admin", "not_password", "Доступ ограничен"),
        ("not_admin", "not_password", "Доступ ограничен"),
    ]
)
def test_check_auth(login_input, password_input, expected_result):
    assert check_auth(login_input, password_input) == expected_result

import pytest

from check_age import check_age


@pytest.mark.parametrize(
    "age_input, expected_result",
    [
        (17, "Доступ запрещён"),
        (18, "Доступ разрешён"),
        (25, "Доступ разрешён"),
    ]
)
def test_check_age(age_input, expected_result):
    assert check_age(age_input) == expected_result

import pytest

from get_cost import get_cost


@pytest.mark.parametrize(
    "weight_input, expected_result",
    [
        (9, "Стоимость доставки: 200 руб."),
        (10, "Стоимость доставки: 200 руб."),
        (11, "Стоимость доставки: 500 руб."),
    ]
)
def test_get_cost(weight_input, expected_result):
    assert get_cost(weight_input) == expected_result

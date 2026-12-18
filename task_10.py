import pytest


def divide_elements(numbers, divider):
    if divider == 0:
        raise ValueError("На ноль делить нельзя")
    new_number_list = []
    for i in numbers:
        new_number_list.append(i/divider)
    return new_number_list


@pytest.mark.parametrize(
    "numbers, divider, expected", 
    [
        ([10, 20, 30], 2, [5.0, 10.0, 15.0]),
        ([-10, -20, 30], 10, [-1.0, -2.0, 3.0]),
        ([1.5, 2.5, 3.5], 0.5, [3.0, 5.0, 7.0]),
        ([10, -5, 2.5], 2.5, [4.0, -2.0, 1.0]),
        ([], 5, []),
        ([10, 20], -2, [-5.0, -10.0]),
    ])
def test_divide_elements(numbers, divider, expected):
    result = divide_elements(numbers, divider)
    assert result == pytest.approx(expected)


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide_elements([10, 20, 30], 0)


def test_divide_by_zero_message():
    with pytest.raises(ValueError, match="На ноль делить нельзя"):
        divide_elements([1, 2, 3], 0)
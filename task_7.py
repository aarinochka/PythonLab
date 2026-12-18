import pytest

def is_strong_password(password):
    upper_symbol = False
    lower_symbol = False
    digit_symbol = False
    special_symbol = False
    if len(password) < 8:
        return False
    for i in password:
        if i.isupper():
            upper_symbol = True
        if i.islower():
            lower_symbol = True
        if i.isdigit():
            digit_symbol = True
        if i in "!@#$%^&*":
            special_symbol = True
    if upper_symbol and lower_symbol and digit_symbol and special_symbol:
        return True
    return False

@pytest.mark.parametrize(
    "password, expected",
    [
       ("1qA^huk", False),
       ("aEr&ioptJG", False),
       ("dr!12lhi0l", False),
       ("JI87$FR45", False),
       ("FtrF56lk9", False),

       ("78Gg$$oko", True),
       ("iJi90**g77", True) ,
    ])
def test_is_strong_password(password, expected):
    assert is_strong_password(password) == expected
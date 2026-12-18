import pytest


def is_pangram(stroka):
    alphabet = "qwertyuiopasdfghjklzxcvbnm"
    for i in alphabet:
        if not i in stroka.lower():
            return False
    return True


@pytest.mark.parametrize(
    "stroka, expected",
    [
        ("qwErtyuI opasdfghJkl zxcvbnm", True),
        ("qaZxwsKx edcrfvtgBdydh cnUjmi bhk,olp", True),
        ("qwErtyuio asdfghjklZx cvbnm", False),
        ("ErtYu ioPasdfghjklzxc vbnm", False),
        ("", False),
        ("qwae:szr. dxt,fcy/gvu! hbij~nokm-pl", True),
        ("qw[sz;x e:r/fc~/j7 ?i3$ r&m", False),
    ],
)
def test_is_pangram(stroka, expected):
    assert is_pangram(stroka) == expected

import pytest
import string

def word_frequency(text):
    count_word = {}
    text = text.lower()
    for i in string.punctuation:
        text = text.replace(i,' ')
    words = []    
    for i in text.split():
        if i !="":
            words.append(i)
    for i in words:
        if not i in count_word:
            count_word[i] = 1
        else:
            count_word[i] += 1
    return count_word

@pytest.fixture
def sample_text():
    return "прив, ПРИВ! пока. ПоКа? пОКА"


@pytest.mark.parametrize("text, expected", [
    ("ало АЛО Ало аЛо алО аЛО АЛо АлО", {"ало": 8}),
    ("пу,,,,(пу.па па  пу)!! пу", {"пу": 4, "па": 2}),
    ("", {}),
    ("   ", {}),
    ("!!! ??? ...", {}),
    ("питон пиТон, джава. ДжаВа? дЖАВА! ПИТОН...", {"питон": 3, "джава": 3}),
])
def test_word_frequency(text, expected):
    assert word_frequency(text) == expected


def test_with_fixture(sample_text):
    expected = {"прив": 2, "пока": 3}
    assert word_frequency(sample_text) == expected

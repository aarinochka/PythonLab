import unittest

def count_vowels(str):
    glas = ['a', 'e', 'y', 'u', 'i', 'o', 'у', 'е', 'ы', 'а', 'о', 'э', 'я', 'и', 'ю' ,'ё' ]
    result = 0
    for i in str.lower():
        if i in glas:
            result += 1
    return result


class TestCount_vowels(unittest.TestCase):
    
    def test_str_is_empty(self):
        self.assertEqual(count_vowels(''), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("qwrtpsdfghjklzxcvbnm"), 0)
        self.assertEqual(count_vowels("вйцкнгшщзхъфвпрлджчсмтьб"), 0)

    def test_big_small(self):
        self.assertEqual(count_vowels("AaKkRrEePpOo"), 6)
        self.assertEqual(count_vowels("АаБбВвЁёЭэМмКк"), 6)

    def test_numbers_symbols(self):
        self.assertEqual(count_vowels("583298,/.!"), 0)
        self.assertEqual(count_vowels("FA89,Looe!/"), 4)
        self.assertEqual(count_vowels("Ё67ёожУа.ю,./!;:"), 6)

unittest.main()
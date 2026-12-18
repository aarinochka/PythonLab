import unittest

def compress_string(stroka):
    if len(stroka) <= 2:
        return stroka
    last_letter = stroka[0]
    count_last_letter = 1
    result_str = ''
    for i in range(1, len(stroka)):
        if stroka[i] == last_letter:
            count_last_letter += 1
        else:
            result_str += last_letter
            result_str += str(count_last_letter)
            last_letter = stroka[i]
            count_last_letter = 1
        if i == len(stroka) -1:
            result_str += last_letter
            result_str += str(count_last_letter)
    if len(stroka) <= len(result_str):
        return stroka
    return result_str

            
class TestCompress_string(unittest.TestCase):

    def test_long_str(self):
        self.assertEqual(compress_string('aaabbaaalllllyyyyy'), 'a3b2a3l5y5')
        self.assertEqual(compress_string('ubllpqqqqqqq'), 'u1b1l2p1q7')
        self.assertEqual(compress_string('llllllllllppp'), 'l10p3')

    def test_uhique_stroks(self):
        self.assertEqual(compress_string('asdfg'), 'asdfg')
        self.assertEqual(compress_string('qwertyuiop'), 'qwertyuiop')

    def test_one_symbol(self):
        self.assertEqual(compress_string('a'), 'a')
        self.assertEqual(compress_string('p'), 'p')

    def test_empty_stroka(self):
        self.assertEqual(compress_string(''), '')

unittest.main()

        



import unittest

def find_common_elements(list1, list2):
    result_list = []
    for i in list1:
        if i in list2 and not i in result_list:
            result_list.append(i)
    return result_list

class TestFind_common_elements(unittest.TestCase):

    def test_common_elements(self):
        self.assertListEqual(find_common_elements([1, 2, 3, 4, 5], [2, 4, 5, 6, 7, 8]), [2, 4, 5])

    def test_no_common_elements(self):
        self.assertListEqual(find_common_elements([1, 2, 3, 4, 5], [6, 7, 8, 9, 0]), [])

    def test_empty_lists(self):
        self.assertListEqual(find_common_elements([],[]), [])

    def test_povtor_elements(self):
        self.assertListEqual(find_common_elements([1, 2, 3, 4, 2, 1, 5], [2, 4, 8, 9, 1]), [1, 2, 4])

unittest.main()
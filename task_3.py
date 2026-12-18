import unittest
import math

def is_prime(number):
    if number <= 1:
        return False
    elif number == 2:
        return True
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False
    return True

class TestIs_prime(unittest.TestCase):

    def test_granichn(self):
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(-7))

    def test_sostav_numbers(self):
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(121))
        self.assertFalse(is_prime(100011))

    def test_prost_numbers(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(13))
        self.assertTrue(is_prime(1019))
        self.assertTrue(is_prime(99991))

unittest.main()





        

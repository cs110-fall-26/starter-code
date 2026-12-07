import unittest
from functions import div, get_factors

class TestDivide(unittest.TestCase):
    def test_round_down(self):
        self.assertEqual(div(3, 2), 1)
    def test_equal(self):
        self.assertEqual(div(2, 2), 1)
    def test_avoid_error(self):
        self.assertEqual(div(3, 0), 0)
    def test_no_raise_error(self):
        raised = False
        try:
            div(1, 0)
        except ZeroDivisionError:
            raised = True
        self.assertFalse(raised)
    def test_raise_type_error(self):
        self.assertRaises(TypeError, div, 1, "1")

class TestFactors(unittest.TestCase):
    def test_10(self):
        factors = [1,2,5,10]
        self.assertListEqual(get_factors(10), factors)
    # TODO Add 5 more test cases

if __name__ == "__main__":
    unittest.main(verbosity=2)

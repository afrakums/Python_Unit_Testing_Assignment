import unittest

from my_sum import sum


class TestSum(unittest.TestCase):

    def test_sum(self):
        self.assertEqual(sum([1, 2, 3]), 6, "Should be 6")


if __name__ == "__main__":
    unittest.main()
"""
Test Results:

The unit test was successful and returned OK.
This means the test ran correctly and the sum() function
produced the expected result. The function correctly added
the values in the list [1, 2, 3] and returned 6.
Since the expected value matched the actual value,
the test passed without any errors.
"""
import unittest

from main import ordinal

class TestOrdinal(unittest.TestCase):
    def test_ordinal_basic(self):
        self.assertEqual(ordinal(1), "1st")
        self.assertEqual(ordinal(2), "2nd")
        self.assertEqual(ordinal(3), "3rd")
        self.assertEqual(ordinal(4), "4th")
        self.assertEqual(ordinal(11), "11th")
        self.assertEqual(ordinal(12), "12th")
        self.assertEqual(ordinal(13), "13th")
        self.assertEqual(ordinal(21), "21st")
        self.assertEqual(ordinal(22), "22nd")
        self.assertEqual(ordinal(23), "23rd")
        self.assertEqual(ordinal(111), "111th")
        self.assertEqual(ordinal(112), "112th")
        self.assertEqual(ordinal(113), "113th")
        self.assertEqual(ordinal(121), "121st")


if __name__ == "__main__":
    unittest.main()
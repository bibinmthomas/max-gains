import unittest

from maxgains import epley


class EpleyTest(unittest.TestCase):
    def test_single_rep_is_the_weight(self):
        self.assertEqual(epley(100, 1), 100)

    def test_ten_reps(self):
        self.assertAlmostEqual(epley(100, 10), 133.33, places=2)

    def test_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            epley(0, 5)
        with self.assertRaises(ValueError):
            epley(100, 0)


if __name__ == "__main__":
    unittest.main()

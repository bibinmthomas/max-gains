import contextlib
import io
import unittest

from maxgains import brzycki, epley, main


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


class BrzyckiTest(unittest.TestCase):
    def test_single_rep_is_the_weight(self):
        self.assertEqual(brzycki(100, 1), 100)

    def test_ten_reps(self):
        self.assertAlmostEqual(brzycki(100, 10), 133.33, places=2)

    def test_rejects_bad_input(self):
        for args in [(0, 5), (100, 0), (100, 37), (100, 40)]:
            with self.assertRaises(ValueError):
                brzycki(*args)


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        main(list(argv))
    return out.getvalue()


class CliTest(unittest.TestCase):
    def test_default_is_epley(self):
        self.assertEqual(run("100", "5"), "Estimated 1RM: 116.7\n")
        self.assertEqual(run("100", "5", "--formula", "epley"), "Estimated 1RM: 116.7\n")

    def test_brzycki(self):
        self.assertEqual(run("100", "10", "--formula", "brzycki"), "Estimated 1RM: 133.3\n")

    def test_unknown_formula(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            main(["100", "5", "--formula", "foo"])


if __name__ == "__main__":
    unittest.main()

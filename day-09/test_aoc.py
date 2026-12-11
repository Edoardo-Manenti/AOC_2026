import unittest

from aoc import part_one, part_two


SMALL = """\
...#..
......
F...F.
L..7..
......
...#..
"""

LARGE = """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""


class CircuitTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(part_one(SMALL), 290521)
        self.assertEqual(part_two(SMALL), 662985)
        self.assertEqual(part_one(LARGE), 1853455)
        self.assertEqual(part_two(LARGE), 2663193)

    def test_loop_does_not_have_to_start_at_top_left(self):
        self.assertEqual(part_two("#F7\n#LJ"), 56060)

    def test_disconnected_loops_are_rejected(self):
        with self.assertRaises(ValueError):
            part_two("F7#F7\nLJ#LJ")


if __name__ == "__main__":
    unittest.main()

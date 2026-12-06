import traceback
import unittest


class ReadingNotesTest(unittest.TestCase):
    def test_pages(self):
        traceback.print_stack()
        self.assertEqual(sum([100, 200, 300]), 600)


unittest.main()

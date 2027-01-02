import unittest

from word_count import count_words


class CountWordsTest(unittest.TestCase):
    def test_words_are_separated_by_any_white_space(self):
        self.assertEqual(count_words("one  two\nthree"), 3)

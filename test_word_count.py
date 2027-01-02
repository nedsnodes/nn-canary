import unittest

from word_count import count_distinct_words, count_words


class CountWordsTest(unittest.TestCase):
    def test_words_are_separated_by_any_white_space(self):
        self.assertEqual(count_words("one  two\nthree"), 3)


class CountDistinctWordsTest(unittest.TestCase):
    def test_a_repeated_word_counts_once_whatever_its_capitals(self):
        self.assertEqual(count_distinct_words("The cat saw the dog"), 4)

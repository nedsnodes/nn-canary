"""Count the words of a text."""


def count_words(text: str) -> int:
    return len(text.split())


def count_distinct_words(text: str) -> int:
    """Count each word once, whether it is written in capitals or not."""
    return len({word.casefold() for word in text.split()})

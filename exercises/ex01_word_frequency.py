"""
Exercise 01: Word frequency

Goal:
    Find the most frequent words in a text.

Requirements:
    - Ignore case ("The" and "the" count as the same word).
    - Ignore punctuation.
    - Return the N most frequent words (default: 5) as (word, count) tuples,
      sorted from most to least frequent.

Concepts: dict, str.translate, collections.Counter, sorting by value.

Expected output:
    [('the', 5), ('cat', 3), ('saw', 2), ('rat', 2), ('and', 1)]
"""

import string
from collections import Counter


def most_frequent_words(text: str, quantity: int = 5) -> list[tuple[str, int]]:
    words = text.lower().translate(str.maketrans("", "", string.punctuation)).split()
    return Counter(words).most_common(quantity)


text = "The cat saw the rat. The rat saw the cat, and the cat ran!"
print(most_frequent_words(text))

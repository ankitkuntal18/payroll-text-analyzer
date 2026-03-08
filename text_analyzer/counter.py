from collections import Counter
from typing import List, Dict


class WordCounter:
    # stop words list
    STOP_WORDS = {
        "the", "and", "is", "at", "which", "on", "a", "an", "as", "are",
        "was", "were", "been", "be", "have", "has", "had", "do", "does", "did"
    }

    def __init__(self):
        self.counter = Counter()
        self.total_words = 0

    def process_text(self, text: str):
        # tokenize by splitting on spaces
        for word in text.split():
            if len(word) < 3:
                continue
            if word in self.STOP_WORDS:
                continue
            self.counter[word] += 1
            self.total_words += 1

    def get_frequency_map(self) -> Dict[str, int]:
        return dict(self.counter)

    def get_top_n(self, n: int):
        return self.counter.most_common(n)

    def get_words_starting_with(self, prefix: str) -> List[str]:
        return sorted([w for w in self.counter if w.startswith(prefix)])

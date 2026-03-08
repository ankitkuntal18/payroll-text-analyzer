from typing import Dict, List


class StatisticsReport:
    def __init__(self, frequency_map: Dict[str, int]):
        self.frequency_map = frequency_map
        self.total_words = sum(frequency_map.values())
        self.unique_words = len(frequency_map)
        self.avg_word_length = self._calculate_avg_length()
        self.longest_word = self._calculate_longest_word()
        self.most_frequent_word = self._calculate_most_frequent()

    def _calculate_avg_length(self) -> float:
        if self.total_words == 0:
            return 0.0
        total_length = sum(len(word) * count for word, count in self.frequency_map.items())
        return total_length / self.total_words

    def _calculate_longest_word(self) -> str:
        if not self.frequency_map:
            return ""
        return max(self.frequency_map.keys(), key=len)

    def _calculate_most_frequent(self) -> str:
        if not self.frequency_map:
            return ""
        return max(self.frequency_map.items(), key=lambda x: x[1])[0]

    def get_top_n_words(self, n: int) -> List[tuple]:
        return sorted(self.frequency_map.items(), key=lambda x: x[1], reverse=True)[:n]

    def get_words_starting_with(self, prefix: str) -> List[str]:
        return sorted([w for w in self.frequency_map if w.startswith(prefix)])

    def export_report(self, output_file_path: str):
        with open(output_file_path, "w", encoding="utf-8") as f:
            f.write(f"Total words: {self.total_words}\n")
            f.write(f"Unique words: {self.unique_words}\n")
            f.write(f"Average word length: {self.avg_word_length:.2f}\n")
            f.write(f"Longest word: {self.longest_word}\n")
            f.write(f"Most frequent word: {self.most_frequent_word}\n")
            f.write("\nWord frequencies:\n")
            for word, count in sorted(self.frequency_map.items(), key=lambda x: x[1], reverse=True):
                f.write(f"{word}: {count}\n")

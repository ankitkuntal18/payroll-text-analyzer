from text_analyzer.reader import TextReader
from text_analyzer.counter import WordCounter
from text_analyzer.report import StatisticsReport


def run_demo():
    input_path = "./text_analyzer/sample.txt"
    output_path = "./text_analyzer/report.txt"

    text = TextReader.read_and_normalize(input_path)
    counter = WordCounter()
    counter.process_text(text)

    freq_map = counter.get_frequency_map()
    report = StatisticsReport(freq_map)

    print("Total words:", report.total_words)
    print("Unique words:", report.unique_words)
    print(f"Average word length: {report.avg_word_length:.2f}")
    print("Longest word:", report.longest_word)
    print("Most frequent word:", report.most_frequent_word)
    print("Top 5 words:", report.get_top_n_words(5))
    print("Words starting with 'te':", report.get_words_starting_with("te"))

    report.export_report(output_path)
    print(f"Report written to {output_path}")


if __name__ == "__main__":
    run_demo()

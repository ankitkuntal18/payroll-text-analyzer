import re


class TextReader:
    @staticmethod
    def read_and_normalize(file_path: str) -> str:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        # normalize to lowercase
        text = text.lower()
        # remove punctuation: keep alphanumeric and spaces
        # replace anything not a-z0-9 or space with space
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        # collapse multiple spaces
        text = re.sub(r"\s+", " ", text).strip()
        return text

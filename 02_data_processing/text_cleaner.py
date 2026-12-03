"""Basic text preprocessing utilities."""


import string

STOPWORDS = {"a", "an", "the", "is", "in", "of", "to", "and"}


def clean_text(text: str) -> str:
    translator = str.maketrans("", "", string.punctuation)
    return text.strip().lower().translate(translator)


def word_count(text: str) -> int:
    cleaned = clean_text(text)
    if not cleaned:
        return 0
    return len(cleaned.split())


def remove_stopwords(text: str) -> list[str]:
    words = clean_text(text).split()
    return [word for word in words if word not in STOPWORDS]


if __name__ == "__main__":
    sample = "  Hello, welcome to the AI System Development World!  "
    print("Cleaned:", clean_text(sample))
    print("Word count:", word_count(sample))
    print("Without stopwords:", remove_stopwords(sample))

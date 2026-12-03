"""Basic text preprocessing utilities."""


def clean_text(text: str) -> str:
    return text.strip().lower()


def word_count(text: str) -> int:
    cleaned = clean_text(text)
    if not cleaned:
        return 0
    return len(cleaned.split())


if __name__ == "__main__":
    sample = "  Hello AI System Development World!  "
    print("Cleaned:", clean_text(sample))
    print("Word count:", word_count(sample))

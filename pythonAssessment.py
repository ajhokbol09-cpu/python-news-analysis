import re
from pathlib import Path


# Locate and read the news article
ARTICLE_PATH = Path(__file__).with_name("news_article.txt")
article_text = ARTICLE_PATH.read_text(encoding="utf-8")

# Pattern used to identify words
WORD_PATTERN = re.compile(
    r"[^\W_]+(?:['’][^\W_]+)*",
    re.UNICODE
)


# 1. Count a specific word
def count_specific_word(text: str, search_word: str) -> int:
    """Count case-insensitive occurrences of a search word."""
    if not search_word:
        return 0

    return text.casefold().count(search_word.casefold())


# 2. Identify the most common word
def identify_most_common_word(text: str) -> str | None:
    """Return the most common word, or None if no words exist."""
    word_counts = {}

    for word in WORD_PATTERN.findall(text.casefold()):
        word_counts[word] = word_counts.get(word, 0) + 1

    if not word_counts:
        return None

    return max(word_counts, key=word_counts.get)


# 3. Calculate average word length
def calculate_average_word_length(text: str) -> float:
    """Calculate average word length without punctuation."""
    words = WORD_PATTERN.findall(text)

    if not words:
        return 0.0

    total_length = 0

    for word in words:
        total_length += sum(character.isalnum() for character in word)

    return total_length / len(words)


# 4. Count paragraphs
def count_paragraphs(text: str) -> int:
    """Count paragraphs separated by blank lines."""
    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    return len([paragraph for paragraph in paragraphs if paragraph.strip()])


# 5. Count sentences
def count_sentences(text: str) -> int:
    """Count sentence-ending punctuation, excluding decimal points."""
    if not text.strip():
        return 1

    sentences = re.findall(
        r"(?:\.{3,}|[!?]+|\.(?!\d))",
        text
    )

    return len(sentences)


# Main program
def main() -> None:
    print("\n===== NEWS ARTICLE ANALYSIS =====")

    print(
        f"Most common word: "
        f"{identify_most_common_word(article_text)}"
    )

    print(
        f"Average word length: "
        f"{calculate_average_word_length(article_text):.2f}"
    )

    print(
        f"Paragraph count: "
        f"{count_paragraphs(article_text)}"
    )

    print(
        f"Sentence count: "
        f"{count_sentences(article_text)}"
    )

    if article_text.strip():

        while True:
            try:
                search_word = input(
                    "\nEnter a word to count (press Enter to finish): "
                ).strip()

            except EOFError:
                break

            if not search_word:
                break

            print(
                f"'{search_word}' occurs "
                f"{count_specific_word(article_text, search_word)} times."
            )

    else:
        print(f"No article text found in {ARTICLE_PATH.name}.")


if __name__ == "__main__":
    main()
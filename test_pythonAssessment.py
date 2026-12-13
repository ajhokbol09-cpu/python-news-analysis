import subprocess
import sys
import unittest
from pathlib import Path

from pythonAssessment import (
    calculate_average_word_length,
    count_paragraphs,
    count_sentences,
    count_specific_word,
    identify_most_common_word,
)


class TextAnalysisTests(unittest.TestCase):
    def test_count_specific_word_counts_case_insensitive_substrings(self):
        self.assertEqual(count_specific_word("News news newsletter", "news"), 3)
        self.assertIs(type(count_specific_word("News news", "news")), int)

    def test_count_specific_word_returns_zero_without_matches(self):
        self.assertEqual(count_specific_word("News article", "sports"), 0)
        self.assertEqual(count_specific_word("News article", ""), 0)
        self.assertIs(type(count_specific_word("News article", "")), int)

    def test_identify_most_common_word_ignores_punctuation_and_case(self):
        self.assertEqual(identify_most_common_word("Go, go! STOP."), "go")
        self.assertIs(type(identify_most_common_word("Go, go!")), str)

    def test_identify_most_common_word_returns_none_without_words(self):
        self.assertIsNone(identify_most_common_word(""))
        self.assertIsNone(identify_most_common_word("... !!!"))

    def test_average_word_length_excludes_punctuation(self):
        self.assertEqual(calculate_average_word_length("Hello, world!"), 5.0)
        self.assertEqual(calculate_average_word_length("can't"), 4.0)
        self.assertEqual(calculate_average_word_length("café!"), 4.0)
        self.assertIs(type(calculate_average_word_length("Hello")), float)

    def test_average_word_length_returns_zero_without_words(self):
        self.assertEqual(calculate_average_word_length(""), 0.0)
        self.assertEqual(calculate_average_word_length("... !!!"), 0.0)
        self.assertIs(type(calculate_average_word_length("")), float)

    def test_count_paragraphs_uses_blank_line_separators(self):
        text = "First paragraph.\n\n\nSecond paragraph.\n \nThird paragraph."
        self.assertEqual(count_paragraphs(text), 3)
        self.assertIs(type(count_paragraphs(text)), int)

    def test_count_paragraphs_returns_one_for_empty_text(self):
        self.assertEqual(count_paragraphs(""), 1)
        self.assertEqual(count_paragraphs("  \n\t  "), 1)
        self.assertIs(type(count_paragraphs("")), int)

    def test_count_sentences_counts_sentence_ending_punctuation(self):
        self.assertEqual(count_sentences("First. Is it? Yes!"), 3)
        self.assertEqual(count_sentences("No punctuation"), 0)
        self.assertEqual(count_sentences('She said, "Go!"\nDid she?'), 2)
        self.assertEqual(count_sentences("Wait... Really?!\nYes."), 3)
        self.assertEqual(count_sentences("The value is 3.14. It is important."), 2)
        self.assertIs(type(count_sentences("First.")), int)

    def test_count_sentences_returns_one_for_empty_text(self):
        self.assertEqual(count_sentences(""), 1)
        self.assertEqual(count_sentences("  \n  "), 1)
        self.assertIs(type(count_sentences("")), int)

    def test_import_does_not_run_interactive_program(self):
        project_dir = Path(__file__).resolve().parent
        result = subprocess.run(
            [sys.executable, "-c", "import pythonAssessment"],
            cwd=project_dir,
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
        )
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()

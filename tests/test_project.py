import unittest

from templates import generate_abstract, generate_introduction
from quality import count_words, calculate_quality_score
from nlp_processor import clean_text, count_sentences


class TestResearchAssistant(unittest.TestCase):

    def test_abstract(self):
        result = generate_abstract(
            "AI",
            "Study AI",
            "Healthcare problem",
            "Research method",
            "AI findings"
        )
        self.assertIn("ABSTRACT", result)

    def test_introduction(self):
        result = generate_introduction(
            "AI",
            "Healthcare problem",
            "Study AI"
        )
        self.assertIn("INTRODUCTION", result)

    def test_word_count(self):
        self.assertEqual(count_words("AI helps research"), 3)

    def test_quality_score(self):
        sections = {
            "Abstract": "Research abstract",
            "Introduction": "Research introduction"
        }
        self.assertEqual(calculate_quality_score(sections), 100.0)

    def test_clean_text(self):
        self.assertEqual(clean_text("HELLO, WORLD!"), "hello world")

    def test_sentence_count(self):
        self.assertEqual(
            count_sentences("AI is useful. AI helps research."),
            2
        )


if __name__ == "__main__":
    unittest.main()
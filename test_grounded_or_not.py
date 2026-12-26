import unittest

from grounded_or_not import check_claim, sentences


class ClaimTests(unittest.TestCase):
    def test_verdicts_and_evidence(self):
        lines = ["Returns are accepted within 30 days."]
        self.assertEqual(check_claim(lines[0], lines), ("supported", (1, lines[0])))
        self.assertEqual(check_claim("Gift wrapping is complimentary.", lines),
                         ("not supported", None))
        self.assertEqual(check_claim("Returns are accepted within 60 days.", lines),
                         ("partly supported", (1, lines[0])))

    def test_sentence_splitting(self):
        self.assertEqual(sentences("Refunds take 2.5 days. Returns are free!"),
                         ["Refunds take 2.5 days.", "Returns are free!"])


if __name__ == "__main__":
    unittest.main()

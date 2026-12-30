import unittest
from checker import check

SOURCE = "Members can borrow up to 5 books."

class CheckerTest(unittest.TestCase):
    def verdict(self, claim):
        return check(claim, SOURCE)[0]["verdict"]

    def test_verdicts(self):
        self.assertEqual(self.verdict("Members can borrow up to 5 books."), "supported")
        self.assertEqual(self.verdict("Members can borrow up to 10 books."), "number mismatch")
        self.assertEqual(self.verdict("The roof has a cafe."), "unsupported")

    def test_known_weakness_negation(self):
        self.assertEqual(self.verdict("Members cannot borrow up to 5 books."), "supported")

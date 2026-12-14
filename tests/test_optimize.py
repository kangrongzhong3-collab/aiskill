import unittest
from factory.optimize import compare
BASE="---\nname: test-skill\ndescription: test\n---\n\nKeep axis.\n"
CASES={"cases":[{"id":"axis","must_include":["Keep axis"]}]}
class OptimizerTests(unittest.TestCase):
    def test_regression(self):
        r=compare(BASE,BASE.replace("Keep axis","Change axis"),CASES)
        self.assertEqual(r["regressions"],["axis"])
        self.assertFalse(r["eligible_for_review"])
    def test_candidate_review(self):
        r=compare(BASE,BASE+"New instruction.\n",CASES)
        self.assertTrue(r["eligible_for_review"])
        self.assertEqual(r["promotion"],"manual_review_required")

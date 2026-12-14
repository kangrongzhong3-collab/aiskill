import unittest
from factory.evolve import better,judge_result
def report(score,fail=False):
    return {"score":score,"hard_fail":fail,"results":[{"id":"a","score":score}]}
class EvolutionTests(unittest.TestCase):
    def test_improvement(self):
        self.assertTrue(better(report(70),report(75)))
        self.assertFalse(better(report(70),report(71)))
    def test_hard_fail(self):
        self.assertFalse(better(report(70),report(99,True)))
    def test_invalid_judge(self):
        with self.assertRaises(ValueError): judge_result('{"score":101,"hard_fail":false,"reason":"x"}')
    def test_valid_judge(self):
        self.assertEqual(judge_result('{"score":80,"hard_fail":false,"reason":"x"}')["score"],80)

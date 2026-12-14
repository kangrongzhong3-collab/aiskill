import unittest
from factory.release import gate,WEIGHTS
def review(role,score):
    return {"case_id":"holdout-1","role":role,"skill_sha256":role,"source":"rendered_video","reviewer":"test reviewer","media_id":role,"generator":"test","settings_id":"same","critical_defects":[],"ratings":{k:score for k in WEIGHTS}}
class ReleaseTests(unittest.TestCase):
    def test_pass(self):
        self.assertTrue(gate("candidate","baseline",["holdout-1"],[review("baseline",80),review("candidate",90)])["eligible_for_manual_release"])
    def test_missing(self):
        self.assertFalse(gate("candidate","baseline",["holdout-1"],[])["eligible_for_manual_release"])
    def test_critical(self):
        c=review("candidate",99);c["critical_defects"]=["identity swap"]
        self.assertFalse(gate("candidate","baseline",["holdout-1"],[review("baseline",80),c])["eligible_for_manual_release"])
    def test_regression(self):
        self.assertFalse(gate("candidate","baseline",["holdout-1"],[review("baseline",95),review("candidate",90)])["eligible_for_manual_release"])

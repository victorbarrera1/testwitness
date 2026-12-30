import unittest
from lab import evaluate
class LabTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.report=evaluate()
 def test_baselines_pass_and_counts_match(self):
  self.assertTrue(all(x['status']=='passed' for x in self.report['baseline'].values()))
  self.assertEqual([x['tests'] for x in self.report['summary'].values()],[10,10])
 def test_scores_are_consistent(self):
  for suite,x in self.report['summary'].items():
   self.assertEqual(x['eligible']+x['not_executed'],24)
   self.assertEqual(x['score'],round(x['killed']/x['eligible']*100,1))
 def test_all_mutants_are_classified(self):
  statuses={r[s]['status'] for r in self.report['results'].values() for s in ('suite_a','suite_b')}
  self.assertTrue(statuses <= {'killed','passed','not_executed','timeout','equivalent'})
  self.assertEqual(len(self.report['mutants']),24)
if __name__=='__main__': unittest.main()

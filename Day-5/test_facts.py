import unittest
from facts import FACTS
class FactDatasetTests(unittest.TestCase):
 def test_fact_count_range(self):self.assertTrue(15<=len(FACTS)<=20)
 def test_no_duplicates(self):self.assertEqual(len(FACTS),len(set(FACTS)))
 def test_no_answer_key_totals(self):
  text=" ".join(FACTS).lower()
  for total in ["480","1300","1,300"]:self.assertNotIn(total,text)
 def test_fact_lines_are_individual(self):self.assertTrue(all(len(f.split())<30 for f in FACTS))
if __name__=="__main__":unittest.main()

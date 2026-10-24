import unittest
from isotonic_confidence_map import run
class Tests(unittest.TestCase):
 def test_known_pav_violation_is_pooled(self):
  r=run({'calibration':[{'id':str(i),'score':x,'label':y}for i,(x,y)in enumerate([(.1,0),(.4,1),(.6,0),(.9,1)])]});self.assertEqual([x['probability']for x in r['fitted_scores']],[0,.5,.5,1])
 def test_equal_scores_are_grouped_before_weighted_fit(self):
  r=run({'calibration':[{'id':'a','score':.1,'label':0},{'id':'b','score':.1,'label':1,'weight':3},{'id':'c','score':.8,'label':1}]});self.assertEqual(r['fitted_scores'][0]['probability'],.75)
 def test_heldout_labels_never_fit_mapping(self):
  d={'calibration':[{'id':'a','score':.2,'label':0},{'id':'b','score':.8,'label':1}],'evaluation':[{'id':'c','score':.5,'label':1}]};a=run(d);d['evaluation'][0]['label']=0;b=run(d);self.assertEqual(a['fitted_scores'],b['fitted_scores']);self.assertNotEqual(a['heldout_weighted_brier_after'],b['heldout_weighted_brier_after'])
 def test_monotone_and_overlap_rejected(self):
  r=run({'calibration':[{'id':str(i),'score':i/10,'label':i%2}for i in range(10)]});p=[x['probability']for x in r['fitted_scores']];self.assertEqual(p,sorted(p))
  with self.assertRaises(ValueError):run({'calibration':[{'id':'a','score':.1,'label':0}],'evaluation':[{'id':'a','score':.9,'label':1}]})

import unittest
from isotonic_confidence_map import run

class DecemberRegression(unittest.TestCase):
    def test_limits_count_only_scores_strictly_outside(self):
        def row(i,score,label):
            return {"id":i,"score":score,"label":label}
        report = run({"calibration":[row("a",0.25,0),row("b",0.75,1)],
                      "evaluation":[row("c",0.1,0),row("d",0.25,0),
                                    row("e",0.75,1),row("f",0.9,1)]})
        self.assertEqual(report["outside_calibration_counts"],{"below_calibration":1,"above_calibration":1})

"""Negative controls exercised against the pinned native record and flags."""
import copy, json, sys
from pathlib import Path
import unittest
from verify import flow, matched, parse

p=Path(sys.argv.pop(1))

class Gates(unittest.TestCase):
    def setUp(self):
        self.flags=json.loads((p/'flow-flags.json').read_text())
        self.headers={k:parse((p/(k+'.grb2')).read_bytes()) for k in ('f24','f48','stage')}

    def test_stage_not_admitted(self):
        self.assertFalse(matched(self.headers))

    def test_wrong_interval(self):
        self.headers['stage']['end']=self.headers['f24']['end']
        with self.assertRaisesRegex(ValueError,'accumulation support'): matched(self.headers)

    def test_forecast_grid(self):
        self.headers['f48']['section3_sha256']='changed'
        with self.assertRaisesRegex(ValueError,'forecast grid'): matched(self.headers)

    def test_duplicate_rejected(self):
        self.flags.append(copy.copy(self.flags[0]))
        with self.assertRaisesRegex(ValueError,'duplicate'): flow(self.flags)

    def test_flag_not_admitted(self):
        self.flags[0]['qualifier']='UNVERIFIED_TEST_FLAG'
        self.assertEqual(flow(self.flags)['exact_hour_approved'],71)

    def test_missing_no_substitution(self):
        self.assertEqual(flow(self.flags[1:])['exact_hour_missing'],['2024-07-09T12:00:00+00:00'])

    def test_wrong_series(self):
        self.flags[0]['parameter_code']='00065'
        with self.assertRaisesRegex(ValueError,'different discharge'): flow(self.flags)

if __name__=='__main__':
    unittest.main()

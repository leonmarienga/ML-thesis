"""Constructed segment controls. No real outcome values requested."""
import unittest
from datetime import datetime, timezone
from certify_iem import classify

WHEN = datetime(2022,1,2,8,30,tzinfo=timezone.utc)
HEADER = b"WGUS83 KDVN 020830\nFLSDVN\n"
EVENT = b"/O.NEW.KDVN.FL.Y.0001.220102T0830Z.220103T0830Z/\n"
GAUGE = b"/CIDI4.N.ER.000000T0000Z.000000T0000Z.000000T0000Z.OO/\n"

class Controls(unittest.TestCase):
    def parse(self, payload):
        return classify(payload,"FLSDVN",WHEN)
    def test_exact(self):
        p=self.parse(HEADER+EVENT+GAUGE)
        self.assertTrue(p["wmo_and_pil_checked"])
        self.assertEqual([x["pvtec"][1] for x in p["segments"]],["Y"])
        self.assertTrue(p["segments"][0]["admitted"])
    def test_cedar_falls(self):
        self.assertEqual(self.parse(HEADER+EVENT+GAUGE.replace(b"CIDI4",b"CEDI4"))["segments"],[])
    def test_wrong_edition(self):
        self.assertFalse(self.parse(HEADER.replace(b"020830",b"020831")+EVENT+GAUGE)["segments"][0]["admitted"])
    def test_other_segment(self):
        self.assertFalse(self.parse(HEADER+EVENT+b"$$\n"+GAUGE)["segments"][0]["admitted"])
    def test_multisite_ambiguous(self):
        p=self.parse(HEADER+EVENT+GAUGE+GAUGE.replace(b"CIDI4",b"CEDI4"))
        self.assertFalse(p["segments"][0]["admitted"])
    def test_correction_separate(self):
        p=self.parse(HEADER+EVENT.replace(b".NEW.",b".COR.")+GAUGE)
        self.assertEqual(p["segments"][0]["pvtec"][0],"COR")

if __name__ == "__main__":
    unittest.main(verbosity=2)

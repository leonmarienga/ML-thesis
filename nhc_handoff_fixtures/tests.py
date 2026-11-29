"""Parser regression checks plus known-case tests using the saved public sources."""
import sys,unittest
from pathlib import Path
S=Path(__file__).parent
sys.argv=[sys.argv[0],str(S/'acquired'),'/tmp/no-output-parser-tests.json']
# Load only function definitions: fixtures are distinct from this regression set.
code=(S/'fixture.py').read_text().split("inputs=list(csv.DictReader")[0]
g={}
exec(compile(code,'fixture.py','exec'),g)
parse=g['parse']
sample=("WTNT24 KWNH 010259\nTCMAT4\n"
  "POST-TROPICAL CYCLONE SYNTHETIC FORECAST/ADVISORY NUMBER 19\n"
  "NWS WEATHER PREDICTION CENTER COLLEGE PARK MD AL992000\n"
  "0300 UTC THU JUN 1 2000\n\nFIXTURE ONLY\n\n$$\nFORECASTER TEST\n")
class ParserTests(unittest.TestCase):
    def test_hand_off(self):
        x=parse(sample.encode(),False)[0]
        self.assertEqual((x['issuer'],x['number'],x['wmo'].isoformat()),('KWNH',19,'2000-06-01T02:59:00+00:00'))
    def test_month_boundary(self):
        x=parse(sample.replace('010259','312359').encode(),False)[0]
        self.assertEqual(x['wmo'].isoformat(),'2000-05-31T23:59:00+00:00')
    def test_explicit_delegation(self):
        b=sample.replace('0300 UTC','ISSUED BY THE NWS WEATHER PREDICTION CENTER COLLEGE PARK MD\n0300 UTC').replace('KWNH','KNHC')
        self.assertEqual(parse(b.encode(),False)[0]['issuer'],'KNHC')
    def test_conflicting_corrected_variant(self):
        b=sample+sample.replace('010259','010302 CCA').replace('FIXTURE ONLY','CORRECTED FIXTURE')
        z=parse(b.encode(),False)
        self.assertEqual(len(z),2)
        self.assertTrue(z[1]['corrected'])
        self.assertNotEqual(z[0]['body_sha256'],z[1]['body_sha256'])
    def test_missing_tail(self):
        self.assertEqual(parse(sample.split('$$')[0].encode(),False),[])
if __name__=='__main__':unittest.main(argv=['tests.py'])

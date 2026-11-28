from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import outcome

URL="https://www.energy.gov/test/report.pdf"
DATES={24:"20240928031000",48:"20240929031000",72:"20240930031000"}
TASK=("Example",URL,DATES)

def sample(stamp="20240928031000",original=URL):
    return {"error":"","response":{"url":URL,"timestamp":DATES[72],"archived_snapshots":{"closest":{
        "status":"200","available":True,"timestamp":stamp,"url":f"https://web.archive.org/web/{stamp}/{original}"}}}}

class ClassificationTests(unittest.TestCase):
    def test_cutoff_is_inclusive_and_not_strict_admission(self):
        r=outcome(TASK,sample())
        self.assertEqual([r["candidate_24h"],r["candidate_48h"],r["candidate_72h"],r["strict_admitted"]],[1,1,1,0])

    def test_later_cutoff_only(self):
        r=outcome(TASK,sample("20240929031001"))
        self.assertEqual([r["candidate_24h"],r["candidate_48h"],r["candidate_72h"]],[0,0,1])

    def test_after_72h(self):
        self.assertEqual(outcome(TASK,sample("20240930031001"))["lookup_class"],"capture_after_latest_cutoff")

    def test_wrong_asset(self):
        self.assertEqual(outcome(TASK,sample(original=URL+"?other"))["lookup_class"],"snapshot_identifier_unresolved")

    def test_no_number_one_document_distinct_from_no_snapshot(self):
        a=sample()
        a["response"]["archived_snapshots"]={}
        self.assertEqual(outcome(TASK,a)["lookup_class"],"no_snapshot_returned")
        self.assertEqual(outcome(("Example","",DATES),a)["lookup_class"],"no_number_1_indexed")

    def test_api_error_is_not_no_snapshot(self):
        self.assertEqual(outcome(TASK,{"error":"HTTP 502","response":None})["lookup_class"],"lookup_error")

    def test_noncanonical_clock(self):
        for s in ["20240931031001","20240928036000","2024092803100",None]:
            with self.subTest(s=s):
                self.assertEqual(outcome(TASK,sample(s))["lookup_class"],"snapshot_identifier_unresolved")

    def test_wrong_echo(self):
        a=sample()
        a["response"]["timestamp"]=DATES[48]
        self.assertEqual(outcome(TASK,a)["lookup_class"],"unparseable_or_mismatched_echo")

if __name__=="__main__":
    unittest.main()

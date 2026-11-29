import unittest
from inventory import derive, extract

class InventoryTests(unittest.TestCase):
    def test_noon_boundary_and_year_gate(self):
        a=derive(dict(case_id="AL172022",anchor_utc="2022-11-10T08:00:00Z"))
        b=derive(dict(case_id="AL172022",anchor_utc="2022-11-10T12:00:00Z"))
        self.assertEqual((a["cycle"],a["start"],a["end"]),("2022-11-08T12:00:00Z","2022-11-09T12:00:00Z","2022-11-10T12:00:00Z"))
        self.assertEqual((b["cycle"],b["start"],b["end"]),("2022-11-09T12:00:00Z","2022-11-10T12:00:00Z","2022-11-11T12:00:00Z"))
        for when in ["2024-09-25T12:00:00Z","2025-09-25T12:00:00Z"]:
            with self.assertRaises(ValueError):
                derive(dict(case_id="ALX"+when[:4],anchor_utc=when))
    def test_hourly_apcp_cannot_substitute(self):
        data=b"83:500:d=2022110812:APCP:surface:23-24 hour acc fcst:\n84:560:d=2022110812:APCP:surface:0-1 day acc fcst:\n85:620:d=2022110812:WEASD:surface:0-1 day acc fcst:\n"
        result=extract(data,"2022-11-08T12:00:00Z",24,1000)
        self.assertEqual((result["start"],result["end_inclusive"]),(560,619))
        bad=[data.replace(b"0-1 day",b"20-24 hour",1),data.split(b"85:")[0],data.replace(b":620:",b":500:"),
             data.replace(b":23-24 hour",b":0-24 hour"),data.replace(b"2022110812",b"2022110912")]
        for wrong in bad:
            with self.assertRaises(ValueError):
                extract(wrong,"2022-11-08T12:00:00Z",24,1000)

if __name__=="__main__":
    unittest.main()

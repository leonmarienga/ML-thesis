import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from gate import gate

T = '2024-08-01T'
base = {'id': 'f', 'kind': 'physical', 'population': 'historical', 'domain': 'supported',
        'form': 'forecast', 'released': T+'09:00:00Z', 'receipt': T+'09:10:00Z',
        'valid': T+'16:00:00Z', 'version': 'A', 'received_version': 'A'}
second = {**base, 'id': 'd', 'kind': 'access', 'form': 'derived', 'sources':['f'],
          'released': T+'09:30:00Z', 'receipt': T+'09:35:00Z'}
fixture = {'view':'event_brief','selected':['d'],'records':[base,second],'cutoff':T+'09:35:00Z'}

class Tests(unittest.TestCase):
    def test_fictional_timelines(self):
        expect = [
            ('valid future forecast', {}, {}, True),
            ('not-yet-valid observation', {'form':'observation'}, {}, False),
            ('completed observation', {'form':'observation','valid':T+'08:45:00Z'}, {}, True),
            ('late dependency before overall cutoff', {'receipt': T+'09:32:00Z'}, {}, False),
            ('latest versus actually received', {'received_version':'B'}, {}, False),
            ('missing receipt', {'receipt':None}, {}, False),
            ('timezone ambiguous', {'receipt':T+'09:10:00'}, {}, False),
            ('zero denotes outside mask', {'domain':'unsupported','numeric_value':0}, {}, False),
            ('authentic funding into operational view', {'kind':'funding'}, {}, False),
            ('mislabelled need as physical', {'population':'synthetic'}, {}, False),
            ('reserved population', {'population':'reserved'}, {}, False),
            ('not yet received derivative', {}, {'receipt':T+'09:35:01Z'}, False),
            ('receipt earlier than issue', {'receipt':T+'08:58:00Z'}, {}, False),
            ('id conflicts', {'id':'d'}, {}, False),
            ('missing parent', {}, {'sources':['gone']}, False),
            ('self-reference', {}, {'sources':['d'],'released':T+'09:35:00Z'}, False),
            ('no direct ancestor', {}, {'sources':[]}, False),
        ]
        for name,a,b,expected in expect:
            with self.subTest(name=name):
                doc=copy.deepcopy(fixture);doc['records'][0].update(a);doc['records'][1].update(b)
                self.assertEqual(gate(doc)['status']=='admit', expected)
                self.assertFalse(gate(doc)['operational_recommendation'])
        self.assertEqual(gate(fixture)['dependencies'],['f'])

    def test_all_lane_and_kind_combinations(self):
        truth = {'archive':{'physical','access','funding','need'},
                 'event_brief':{'physical','access'},'simulation':{'fictional'}}
        for view, allowed in truth.items():
            for kind in ('physical','access','funding','need','fictional','other'):
                for population in ('historical','synthetic','reserved'):
                    doc={**fixture,'view':view,'selected':['f'],'records':[{**base,'kind':kind,'population':population}]}
                    with self.subTest(view=view,kind=kind,population=population):
                        want=kind in allowed and population==('synthetic' if view=='simulation' else 'historical')
                        self.assertEqual(gate(doc)['status']=='admit',want)

    def test_transitive(self):
        doc=copy.deepcopy(fixture)
        end={**second,'id':'final','sources':['d'],'released':T+'09:37:00Z','receipt':T+'09:38:00Z'}
        doc['records'].append(end)
        doc['selected']=['final'];doc['cutoff']=T+'09:38:00Z'
        self.assertEqual(gate(doc)['dependencies'],['d','f'])
        doc['records'][0]['version']='late-correction'
        self.assertEqual(gate(doc)['status'],'withhold')
        self.assertEqual(gate({**fixture,'selected':'d'})['status'],'withhold')

    def test_export_wire_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'evidence.json'
            for receipt,code in [(T+'09:35:00Z',0),(None,2)]:
                doc=copy.deepcopy(fixture);doc['records'][1]['receipt']=receipt
                p.write_text(json.dumps(doc))
                r=subprocess.run([sys.executable,str(Path(__file__).with_name('gate.py')),str(p)],capture_output=True,text=True)
                result=json.loads(r.stdout)
                self.assertEqual(r.returncode,code)
                self.assertNotIn('records',result)
                self.assertFalse(result['operational_recommendation'])

            p.write_text('{')
            r=subprocess.run([sys.executable,str(Path(__file__).with_name('gate.py')),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(json.loads(r.stdout)['status'],'withhold')

if __name__=='__main__':
    unittest.main()

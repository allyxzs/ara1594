
import json,os,re,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from witness_organizer.core import DEMO,analyze,metrics
from witness_organizer.web import PAGE
from witness_organizer.grafico import svg
class Core(unittest.TestCase):
 def test_demo_total(self):self.assertGreater(analyze(DEMO)["total"],0)
 def test_metrics(self):self.assertTrue(all(v>=0 for _,v in metrics(analyze(DEMO))))
 def test_grafico_deterministic(self):self.assertEqual(svg(metrics(analyze(DEMO))),svg(metrics(analyze(DEMO))))

 def test_conflict_detected(self):
  r=analyze(DEMO);self.assertEqual(r["conflict_count"],1);self.assertEqual(r["conflicts"][0]["spread_minutes"],45)
 def test_unsigned(self):self.assertEqual(analyze(DEMO)["unsigned"],1)
 def test_sorted(self):
  d=[x["date"] for x in analyze(DEMO)["timeline"]];self.assertEqual(d,sorted(d))

class I18n(unittest.TestCase):
 def test_selector_and_storage(self):
  for s in ["data-l=\"en\"","data-l=\"pt\"","data-l=\"es\"","localStorage","EN","PT","ES"]:self.assertIn(s,PAGE)
 def test_dict_keys_equal(self):
  m=re.search(r"const I18N=(\{.*?\});\nlet lang",PAGE,re.S);d=json.loads(m.group(1))
  self.assertEqual(set(d),{"en","pt","es"});self.assertEqual(set(d["en"]),set(d["pt"]));self.assertEqual(set(d["en"]),set(d["es"]))
 def test_readmes_link(self):
  root=os.path.join(os.path.dirname(__file__),"..")
  for f in ["README.md","README.pt-BR.md","README.es.md"]:
   txt=open(os.path.join(root,f),encoding="utf-8").read()
   for link in ["README.md","README.pt-BR.md","README.es.md"]:self.assertIn(link,txt)
   self.assertIn("demo.gif",txt)
if __name__=="__main__":unittest.main()

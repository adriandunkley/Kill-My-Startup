# Author: Adrian Dunkley
"""Release verification written 2026-12-03; not the lost original test source."""
from pathlib import Path
import copy, importlib.util, json, subprocess, sys, tempfile, unittest

ROOT=Path(__file__).resolve().parents[2]
SCRIPT=ROOT/'skills/kill-my-startup/scripts/unit_economics.py'
spec=importlib.util.spec_from_file_location('unit_economics',SCRIPT)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
EXAMPLE=ROOT/'examples/kill-my-startup/guesthouse-assistant.json'

class EconomicsVerification(unittest.TestCase):
 def setUp(self):self.p=json.loads(EXAMPLE.read_text())
 def test_constructed_article_arithmetic(self):
  r=m.calculate(self.p);self.assertEqual(float(r['contribution_per_unit']),46);self.assertEqual(r['break_even_units'],20)
 def test_break_even_rounds_up(self):
  self.p['fixed_costs']='921';self.assertEqual(m.calculate(self.p)['break_even_units'],21)
 def test_unknown_fixed_costs_not_zero(self):
  del self.p['fixed_costs'];r=m.calculate(self.p);self.assertIsNone(r['break_even_units']);self.assertEqual(r['status'],'fixed_costs_unknown')
 def test_no_positive_contribution(self):
  for cost in ['76','80']:
   self.p['variable_costs']={'total':cost};r=m.calculate(self.p);self.assertIsNone(r['break_even_units']);self.assertEqual(r['status'],'no_positive_contribution')
 def test_missing_unknown_fields_rejected(self):
  for key in ['price','currency','variable_costs']:
   p=copy.deepcopy(self.p);del p[key]
   with self.assertRaises(ValueError):m.calculate(p)
  self.p['profit']='guaranteed'
  with self.assertRaises(ValueError):m.calculate(self.p)
 def test_bad_amounts_rejected(self):
  for bad in [True,-1,'NaN','Infinity','1e19',None,[],{}]:
   with self.subTest(bad=bad), self.assertRaises(ValueError):m.amount(bad,'amount')
 def test_currency_fee_and_cost_names(self):
  for key,value in [('currency','usd'),('currency','J$'),('revenue_fee_rate','1.01'),('variable_costs',{}),('variable_costs',{'':1})]:
   p=copy.deepcopy(self.p);p[key]=value
   with self.subTest(key=key,value=value),self.assertRaises(ValueError):m.calculate(p)
 def test_duplicate_json_rejected_in_actual_cli(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/'input.json';p.write_text('{"price":80,"price":90}')
   r=subprocess.run([sys.executable,str(SCRIPT),str(p)],capture_output=True,text=True)
   self.assertEqual(r.returncode,2);self.assertEqual(r.stdout,'');self.assertIn('Duplicate JSON key',r.stderr)
 def test_actual_cli_matches_function(self):
  r=subprocess.run([sys.executable,str(SCRIPT),str(EXAMPLE)],capture_output=True,text=True,check=True)
  self.assertEqual(json.loads(r.stdout),m.calculate(self.p))

if __name__=='__main__':unittest.main()

import unittest,csv,tempfile
from pathlib import Path
from datetime import datetime,timedelta
from task import get_price,is_open,validate_order,save_order,FIELDS
class Day4Tests(unittest.TestCase):
 def test_price_validation(self):
  self.assertIn("240",get_price("cupcakes",3));self.assertIn("not on menu",get_price("donut").lower())
  for qty in [0,-1,True,1.5]:self.assertIn("positive",get_price("cupcake",qty).lower())
 def test_hours_lookup(self):self.assertIn("10 am to 6 pm",is_open("Sunday"));self.assertIn("weekday",is_open("holiday").lower())
 def test_notice(self):
  now=datetime.now().astimezone();soon=(now+timedelta(hours=2)).strftime("%Y-%m-%d %H:%M");later=(now+timedelta(hours=30)).strftime("%Y-%m-%d %H:%M")
  with self.assertRaises(ValueError):validate_order("Ravi","cupcake",1,soon,now=now)
  self.assertEqual(validate_order("Ravi","cupcake",1,later,now=now).name,"Ravi")
 def test_csv_success_header_row(self):
  now=datetime.now().astimezone();pickup=(now+timedelta(hours=30)).strftime("%Y-%m-%d %H:%M")
  order=validate_order("Meena","plum cakes",2,pickup,now=now)
  with tempfile.TemporaryDirectory() as tmp:
   file=Path(tmp)/"orders.csv";save_order(order,csv_path=file,worksheet=False)
   with file.open(encoding="utf-8") as f: rows=list(csv.reader(f))
   self.assertEqual(rows[0],FIELDS);self.assertEqual(rows[1][0],"Meena");self.assertEqual(rows[1][-1],"1000")
 def test_success_sheet_path_with_fake_worksheet(self):
  class FakeSheet:
   def __init__(self):self.rows=[]
   def get_all_values(self):return self.rows
   def append_row(self,row):self.rows.append(list(row))
  now=datetime.now().astimezone();pickup=(now+timedelta(hours=30)).strftime("%Y-%m-%d %H:%M")
  order=validate_order("Ravi","cupcakes",2,pickup,now=now);sheet=FakeSheet()
  result=save_order(order,worksheet=sheet)
  self.assertIn("Google Sheets",result);self.assertEqual(sheet.rows[0],FIELDS);self.assertEqual(sheet.rows[1][0],"Ravi")
if __name__=="__main__":unittest.main()

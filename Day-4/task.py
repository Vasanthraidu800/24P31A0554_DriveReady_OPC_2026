"""Day 4 OPC tools and validated order logging. Sheets are optional; CSV fallback is supported."""
from __future__ import annotations
import csv,os
from datetime import datetime
from pathlib import Path
from typing import Literal,Optional
from pydantic import BaseModel,Field,ValidationError
MENU={"plum cake":500,"chocolate cake":650,"cupcake":80}
HOURS={d:"9 am to 8 pm" for d in ["monday","tuesday","wednesday","thursday","friday","saturday"]};HOURS["sunday"]="10 am to 6 pm"
FIELDS=["name","item","qty","pickup_datetime","eggless","total_rupees"]
try:
 from langchain.tools import tool
except ImportError:
 def tool(f):return f
class Order(BaseModel):
 name:str=Field(min_length=1)
 item:Literal["plum cake","chocolate cake","cupcake"]
 qty:int=Field(strict=True,ge=1)
 pickup_datetime:str
 eggless:bool=False
class OrderDraft(BaseModel):
 name:Optional[str]=None
 item:Optional[str]=None
 qty:Optional[int]=Field(default=None,ge=1)
 pickup_datetime:Optional[str]=None
 eggless:Optional[bool]=None
def norm_item(item):
 key=item.strip().lower()
 return {"cupcakes":"cupcake","cupcake(s)":"cupcake","plum cakes":"plum cake","chocolate cakes":"chocolate cake"}.get(key,key)
def get_price(item:str,qty:int=1)->str:
 """Calculate the total price for a menu item and a positive whole-number quantity."""
 item=norm_item(item)
 if item not in MENU:return f"Not on menu. Available: {', '.join(MENU)}."
 if isinstance(qty,bool) or not isinstance(qty,int) or qty<1:return "Quantity must be a positive whole number."
 return f"{qty} x {item} = Rs {MENU[item]*qty:,}."
def is_open(day:str)->str:
 """Look up listed opening hours for a weekday; holiday hours are not inferred."""
 h=HOURS.get(day.strip().lower())
 return f"Open {h} on {day}." if h else "Please specify a weekday; holiday hours are not listed."
def parse_pickup(value):
 try:dt=datetime.fromisoformat(value.strip())
 except (ValueError,AttributeError) as e:raise ValueError("Use pickup date/time ISO format YYYY-MM-DD HH:MM") from e
 if dt.tzinfo is None:dt=dt.astimezone()
 return dt
def validate_order(name,item,qty,pickup_datetime,eggless=False,now=None):
 order=Order(name=name.strip(),item=norm_item(item),qty=qty,pickup_datetime=pickup_datetime,eggless=eggless)
 dt=parse_pickup(order.pickup_datetime);current=now or datetime.now().astimezone()
 if current.tzinfo is None:current=current.astimezone()
 if (dt-current).total_seconds()<24*3600:raise ValueError("At least 24 hours notice is required.")
 return order
_sheet=None;_sheet_error=None

def get_sheet():
 """Authorize and cache the configured worksheet. Return None if Sheets is unavailable."""
 global _sheet,_sheet_error
 if _sheet is not None:return _sheet
 if _sheet_error:return None
 try:
  import gspread
  from google.oauth2.service_account import Credentials
  credentials=Credentials.from_service_account_file(os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE","service_account.json"),scopes=["https://www.googleapis.com/auth/spreadsheets"])
  gc=gspread.authorize(credentials)
  title=os.getenv("GOOGLE_SHEET_NAME","Sweet Crumbs Orders")
  try:_sheet=gc.open(title).sheet1
  except gspread.SpreadsheetNotFound:
   created=gc.create(title);_sheet=created.sheet1
  if not _sheet.get_all_values():_sheet.append_row(FIELDS)
  # Optional sharing to owner email (configured by env); service account owns new sheet otherwise.
  owner_email=os.getenv("GOOGLE_SHEET_OWNER_EMAIL")
  if owner_email and _sheet.spreadsheet: _sheet.spreadsheet.share(owner_email,perm_type="user",role="writer")
  return _sheet
 except Exception as e:
  _sheet_error=str(e);return None
def save_order(order,csv_path="orders.csv",worksheet=None):
 """Append a validated order to Sheets if configured, otherwise to local CSV."""
 row=[order.name,order.item,order.qty,order.pickup_datetime,"yes" if order.eggless else "no",MENU[order.item]*order.qty]
 ws=None if worksheet is False else (worksheet if worksheet is not None else get_sheet())
 if ws is not None:
  if not ws.get_all_values():ws.append_row(FIELDS)
  ws.append_row(row);return "Order saved to Google Sheets."
 p=Path(csv_path);exists=p.exists() and p.stat().st_size>0
 with p.open("a",newline="",encoding="utf-8") as f:
  w=csv.writer(f)
  if not exists:w.writerow(FIELDS)
  w.writerow(row)
 return f"Saved to CSV: {p}"
@tool
def price_tool(item:str,qty:int=1)->str:
 """Use for menu price and total requests; returns a reliable calculated total."""
 return get_price(item,qty)
@tool
def hours_tool(day:str)->str:
 """Use to look up the bakery's published hours for a weekday."""
 return is_open(day)
@tool
def log_order_tool(name:str,item:str,qty:int,pickup_datetime:str,eggless:bool=False)->str:
 """Validate and save an order; requires name, listed item, quantity and pickup date/time."""
 try:return save_order(validate_order(name,item,qty,pickup_datetime,eggless))
 except (ValidationError,ValueError,KeyError) as exc:return f"Order not saved: {exc}. Ask the customer to clarify."
@tool
def tool1(item:str,qty:int=1)->str:
 """Does stuff with an item and number."""
 return get_price(item,qty)
@tool
def tool2(day:str)->str:
 """Returns information."""
 return is_open(day)

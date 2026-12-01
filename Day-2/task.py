"""Day 2: prompt engineering, flower-shop classifier, JSON, Python and memory using Groq."""
import os,json,re
from functools import wraps
from groq import Groq
from getpass import getpass
try:
 from google.colab import userdata
 colab_key=userdata.get("GROQ_API_KEY")
except Exception: colab_key=None
key=os.getenv("GROQ_API_KEY") or colab_key or getpass("Groq key (hidden): ")
if not key:raise RuntimeError("GROQ_API_KEY required")
os.environ["GROQ_API_KEY"]=key
MODEL=os.getenv("GROQ_MODEL","openai/gpt-oss-20b");client=Groq(api_key=key)
def ask(messages,temp=0):
 return client.chat.completions.create(model=MODEL,messages=messages,temperature=temp).choices[0].message.content
CATALOGUE={"rose bouquet":499,"sunflower bouquet":399,"tulip bouquet":699,"mixed flower bouquet":599,"heart shaped bouquet":899,"mini bouquet":249,"custom bouquet":999,"premium bouquet":1499}
SYSTEM=f"ROLE: Preety Phool Flowers customer assistant. FACTS: Sample catalogue {CATALOGUE}. RULES: Never invent prices, stock, discounts, delivery promises, or confirmed orders; ask the owner if unsure. Answer only flower-business questions, politely in English or Telugu, under 50 words."
# few-shot classification with 10 messages, including edge-style phrasing
CLASSIFIER_SYSTEM="Classify the flower-shop message as exactly one label: order, question, complaint. Return one word."
def classify(msg):
 return ask([{"role":"system","content":CLASSIFIER_SYSTEM},{"role":"user","content":"I need two rose bouquets for Friday."},{"role":"assistant","content":"order"},{"role":"user","content":"How much is a sunflower bouquet?"},{"role":"assistant","content":"question"},{"role":"user","content":"My flowers arrived damaged."},{"role":"assistant","content":"complaint"},{"role":"user","content":msg}]).strip().lower()
classifier_cases=[("Please book 3 rose bouquets","order"),("Price of tulips?","question"),("The flowers arrived broken","complaint"),("I want to place an order","order"),("Do you have sunflowers?","question"),("Wrong flowers delivered","complaint"),("Can you reserve a mixed bouquet for Friday?","order"),("Is a custom bouquet available?","question"),("My bouquet is damaged","complaint"),("Need a bouquet for my mother","order")]
ORDER_PROMPT="Extract name,item,qty,date,customized from the customer message. Return JSON only, null for unknown, do not guess."
def parse_json_response(text):
 cleaned=re.sub(r"^```(?:json)?\s*","",text.strip(),flags=re.I);cleaned=re.sub(r"\s*```$","",cleaned)
 try:return json.loads(cleaned)
 except json.JSONDecodeError as err:return {"parse_error":str(err),"raw_response":text}
def get_price(item,qty=1):
 """Calculate the sample flower catalogue total for a positive whole quantity.
 Args: item: listed bouquet; qty: count.
 Returns: total in rupees.
 Raises: ValueError if item is unknown or qty is invalid.
 """
 key=item.lower().strip()
 if key not in CATALOGUE:raise ValueError("Unknown bouquet in catalogue")
 if isinstance(qty,bool) or not isinstance(qty,int) or qty<1:raise ValueError("Quantity must be a positive integer")
 return CATALOGUE[key]*qty
def log_call(fn):
 @wraps(fn)
 def wrapper(*args,**kwargs):
  print("Calling",fn.__name__);value=fn(*args,**kwargs);print("Result:",value);return value
 return wrapper
@log_call
def total(item,qty=1):
 """Calculate a bouquet total from the flower catalogue."""
 return get_price(item,qty)
def memory_trial(limit):
 history=[]
 def send(q):
  answer=ask([{"role":"system","content":SYSTEM}]+history[-2*limit:]+[{"role":"user","content":q}])
  history.extend([{"role":"user","content":q},{"role":"assistant","content":answer}]);return answer
 send("My name is Ravi.");send("Suggest flowers for a birthday.");return send("What is my name?")
if __name__=="__main__":
 print("Flower shop reply:",ask([{"role":"system","content":SYSTEM},{"role":"user","content":"Suggest a bouquet under Rs 500."}]))
 score=0
 for m,expected in classifier_cases:
  predicted=classify(m);ok=expected in predicted;score+=int(ok);print(("PASS" if ok else "FAIL"),m,predicted,expected)
 print(f"Classifier accuracy: {score}/{len(classifier_cases)} = {score/len(classifier_cases):.0%}")
 raw=ask([{"role":"system","content":ORDER_PROMPT},{"role":"user","content":"Hi, I am Ravi. I need 2 rose bouquets for 28 Dec 2026, customized wrapping."}]);print("Raw JSON:",raw);print("Parsed JSON:",json.dumps(parse_json_response(raw),indent=2))
 print("3 rose bouquet total:",total("rose bouquet",3));print("Missing flower:",CATALOGUE.get("lotus bouquet","Not available"))
 memory_results={}
 for limit in [1,2,4]:memory_results[limit]=memory_trial(limit);print(f"Memory {limit} turns:",memory_results[limit])
 rule_question="Can you deliver in one hour?";plain="You are a friendly flower shop assistant.";print("No rules:",ask([{"role":"system","content":plain},{"role":"user","content":rule_question}]));print("With rules:",ask([{"role":"system","content":SYSTEM},{"role":"user","content":rule_question}]))
 questions=["What bouquets are available?","How much is a rose bouquet?","Can I customize a bouquet?","Which bouquet is best for birthday?","Options under Rs 500?","Can you deliver today?","Three sunflower bouquets total?","Can I add a greeting card?","What if flowers arrive damaged?","How do I order?"]
 print("Customer questions:\n"+"\n".join(f"{i}. {q}" for i,q in enumerate(questions,1)))
 from pathlib import Path
 with open(Path(__file__).resolve().parent/"RESULTS.md","a",encoding="utf-8") as f:
  f.write("\n## Live Day 2 run\nClassifier accuracy: "+f"{score}/{len(classifier_cases)} ({score/len(classifier_cases):.0%})\n")
  f.write("Memory trials:\n"+"\n".join(f"{k} turns: {v}" for k,v in memory_results.items())+"\n\n")
 print("Run-specific classifier and memory outcomes appended to Day-2/RESULTS.md")

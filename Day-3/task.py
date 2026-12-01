"""Day 3: Groq + LangChain chatbot, test CSV, prompt comparison and agent intro."""
import os,csv,re
from getpass import getpass
try:
 from google.colab import userdata
 colab_key=userdata.get("GROQ_API_KEY")
except Exception:colab_key=None
key=os.getenv("GROQ_API_KEY") or colab_key or getpass("Groq key (hidden): ")
if not key:raise RuntimeError("GROQ_API_KEY required")
os.environ["GROQ_API_KEY"]=key
MODEL=os.getenv("GROQ_MODEL","openai/gpt-oss-20b")
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent
BASE_SYSTEM="Friendly bakery assistant. Facts: plum cake Rs 500; chocolate cake Rs 650; cupcakes Rs 80 each; all cakes have eggless versions; orders need 24 hours notice. Unknown facts: say you will check with the owner. Never promise delivery. Be concise and calculate carefully."
IMPROVED_SYSTEM=BASE_SYSTEM+" Ask clarifying questions if an order is incomplete. Do not guess stock, allergens, delivery, or customization. Mention 24-hour notice for same-day requests. Calculate totals from the stated prices."
def answer(question,system=IMPROVED_SYSTEM,temperature=0,history=None):
 model=ChatGroq(model=MODEL,temperature=temperature,api_key=key)
 prompt=ChatPromptTemplate.from_messages([("system",system),MessagesPlaceholder("history"),("human","{question}")])
 chain=prompt|model|StrOutputParser()
 return chain.invoke({"history":history or [],"question":question})
def normalize(s):return re.sub(r"[^a-z0-9]","",s.lower())
def matches_expected(text,alternatives):
 norm=normalize(text)
 for phrase in alternatives:
  p=normalize(phrase)
  if p and p in norm:return True
  digits=re.sub(r"\D","",phrase)
  if len(digits)>=2 and digits in re.sub(r"\D","",text):return True
 return False
def load_tests():
 p=os.path.join(os.path.dirname(__file__),"tests.csv")
 with open(p,encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def run_tests(system,temperature):
 rows=load_tests();passed=0
 for row in rows:
  answer_text=answer(row["question"],system=system,temperature=temperature)
  ok=matches_expected(answer_text,row["expected_any"].split("|"));passed+=int(ok)
  print(("PASS" if ok else "FAIL"),row["question"],"=>",answer_text)
 rate=passed/len(rows) if rows else 0
 print(f"Rate: {passed}/{len(rows)} ({rate:.0%})")
 return rate
if __name__=="__main__":
 # Chat-history example
 history=[]
 def chat(q):
  ans=answer(q,history=history);history.extend([("human",q),("ai",ans)]);return ans
 print(chat("My name is Ravi. Do you make eggless cakes?"));print(chat("What is my name?"))
 print("\nIMPROVED PROMPT — 10-case test")
 improved_rate=run_tests(IMPROVED_SYSTEM,0)
 BASELINE_SYSTEM="You are a bakery assistant. Answer customer questions politely."
 print("\nBASELINE PROMPT — separate 10-case test")
 baseline_rate=run_tests(BASELINE_SYSTEM,0)
 print(f"\nBaseline={baseline_rate:.0%}; Improved={improved_rate:.0%}; difference={improved_rate-baseline_rate:+.0%}")
 print("\nImproved prompt, temperature 1.0")
 high_temp_rate=run_tests(IMPROVED_SYSTEM,1.0)
 print(f"Temperature 0={improved_rate:.0%}; Temperature 1.0={high_temp_rate:.0%}")
 classifications=[("Calculate 18% tax", "Plain Python", "Deterministic arithmetic is exact and needs no language generation."),("Write a birthday note", "Single LLM call", "One text-generation step; no tools or state needed."),("Check current stock and create an order", "AI agent", "Requires live lookup and an action tool with decision-making between them.")]
 print("\nTask classification:")
 for task,category,reason in classifications:print(f"- {task}: {category}. Reason: {reason}")
 agent=create_agent(model=ChatGroq(model=MODEL,temperature=0,api_key=key),tools=[],system_prompt=IMPROVED_SYSTEM)
 res=agent.invoke({"messages":[{"role":"user","content":"Do you make eggless cakes?"}]});print("Agent response:",res["messages"][-1].content)
 from pathlib import Path
 with open(Path(__file__).resolve().parent/"RESULTS.md","a",encoding="utf-8") as f:
  f.write(f"\n## Live Day 3 evaluation run\nBaseline: {baseline_rate:.0%}\nImproved prompt: {improved_rate:.0%}\nTemperature 1.0: {high_temp_rate:.0%}\nDelta: {improved_rate-baseline_rate:+.0%}\n")

import subprocess
import csv
from google import genai
from google.genai import errors

result = subprocess.run(
    ["/usr/bin/security", "find-generic-password",
     "-s", "gift-shop-gemini", "-a", "gift-shop-app", "-w"],
    capture_output=True,
    text=True,
)
key = result.stdout.strip()
if result.returncode != 0 or not key:
    raise SystemExit("Couldn't read the Gemini key from Keychain.")

client = genai.Client(api_key=key)
with open("sales.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
top_product = max(rows, key=lambda row: int(row["units_sold"]))

sales_lines = []
profits = {}
for row in rows:
    units = int(row["units_sold"])
    price = int(row["unit_price"])
    cost_text = (row.get("total_cost") or "").strip()
    revenue = units * price
    profit = revenue - int(cost_text) if cost_text else None
    if profit is not None:
        profits[row["product"]] = profit
    profit_text = f"₹{profit}" if profit is not None else "unknown (cost missing)"
    sales_lines.append(
        f'{row["product"]}: {units} units, revenue ₹{revenue}, profit {profit_text}'
    )

sales_data = "\n".join(sales_lines)
question = input("Ask about sales: ")
missing_costs = [
    row["product"] for row in rows
    if not (row.get("total_cost") or "").strip()
]
q = question.lower()
is_comparison = any(word in q for word in ("more", "most", "higher", "highest", "compare"))

if "profit" in q and is_comparison and missing_costs:
    print("Cannot compare profit. Missing cost for: " + ", ".join(missing_costs))
    raise SystemExit
if "profit" in q and is_comparison:
    highest = max(profits.values())
    winners = [name for name, amount in profits.items() if amount == highest]
    if len(winners) == 1:
        print(f"{winners[0]} made the most profit: ₹{highest}.")
    else:
        print(f"Tie: {', '.join(winners)} each made ₹{highest}.")
    raise SystemExit
prompt = f"""Answer only from the For a comparison, state the winner first, then show the values. If the values are equal, say it is a tie. data below.
If a fact is missing, say what is missing.
{sales_data}
Top seller calculated by Python: {top_product["product"]} ({top_product["units_sold"]} units)
Question: {question}"""

try:
    reply = client.models.generate_content(
               model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    print(reply.text)
except errors.APIError as error:
          print("Google error:", error.code, str(error.message or "").replace(key, "[hidden]"))
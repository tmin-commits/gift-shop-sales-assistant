import csv
from pathlib import Path


def profit_winner():
    path = Path(__file__).with_name("sales.csv")
    with path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        return "No sales data found."

    profits = {}
    for row in rows:
        name = row["product"]
        cost = (row.get("total_cost") or "").strip()
        if not cost:
            return f"Cannot compare profit. Missing cost for: {name}"
        revenue = int(row["units_sold"]) * int(row["unit_price"])
        profits[name] = revenue - int(cost)

    highest = max(profits.values())
    winners = [name for name in profits if profits[name] == highest]
    if len(winners) > 1:
        return f"Tie: {', '.join(winners)} each made ₹{highest}."
    return f"{winners[0]} made the most profit: ₹{highest}."
def get_product_profit(product_name):
    path = Path(__file__).with_name("sales.csv")
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            if row["product"] == product_name:
                cost = row["total_cost"].strip()
                if not cost:
                    return None
                revenue = int(row["units_sold"]) * int(row["unit_price"])
                return revenue - int(cost)
    return None
def ask_gemini(question, policy_note=None):
    import subprocess
    from google import genai
    from google.genai import errors

    result = subprocess.run(
        ["/usr/bin/security", "find-generic-password",
         "-s", "gift-shop-gemini", "-a", "gift-shop-app", "-w"],
        capture_output=True, text=True,
    )
    if result.returncode != 0 or not result.stdout.strip():
        return "Couldn't read the Gemini key from Keychain."

    path = Path(__file__).with_name("sales.csv")
    with path.open(encoding="utf-8", newline="") as file:
        data = "\n".join(
            f'{row["product"]}: {row["units_sold"]} units sold'
            for row in csv.DictReader(file)
        )

    prompt = f"Answer only from this data. Say what is missing if needed.\n{data}\nQuestion: {question}"
    if policy_note is not None:
        prompt = (
            "Answer using only the policy note below. "
            "If the note doesn't contain the answer, say the information is missing.\n"
            f"Policy note: {policy_note}\nQuestion: {question}"
        )
    client = genai.Client(api_key=result.stdout.strip())
    try:
        reply = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
        return reply.text or "Gemini returned no text."
    except errors.APIError as error:
        return f"Gemini API error: {error.code}."
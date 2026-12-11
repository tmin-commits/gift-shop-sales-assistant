from getpass import getpass
from google import genai

key = getpass("Paste your new Gemini API key: ")
client = genai.Client(api_key=key)

question = input("Ask about sales: ")
prompt = f"""Answer only from the data below.
If a fact is missing, say what is missing.
Gift Hamper units sold: 3
Photo Magazine units sold: 8
Question: {question}"""

reply = client.interactions.create(
    model="gemini-3.1-flash-lite",
    input=prompt,
)
print(reply.output_text)

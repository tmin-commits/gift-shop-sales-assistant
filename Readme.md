# Gift Shop Sales Assistant

A local Streamlit app that answers sales and policy questions for a fictional gift shop. It uses Python for profit calculations and Gemini for answers based on shop notes.

## How it works

- **Sales:** Python reads `sales.csv` to calculate a product's profit or compare profits. If a cost needed for a comparison is missing, the app says so instead of guessing. Sales questions about units sold use Gemini.
- **Policies:** Python picks a relevant note from `policies/` using keywords. Gemini answers from that note, and the app displays the source filename. If the note doesn't contain the answer, the app is instructed to say what's missing.

## Run locally on macOS

From the project folder, create a virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Start the app and open the local URL shown in the terminal:

```bash
python3 -m streamlit run web_app.py --server.address 127.0.0.1
```

You can try the profit examples without a Gemini API key. To try policy or units-sold questions, save your own Gemini API key in macOS Keychain Access with item name `gift-shop-gemini` and account name `gift-shop-app`. Never commit the key to GitHub.

## Try it

| Mode | Ask | Expected result |
| --- | --- | --- |
| Sales | What is the profit for Photo Magazine? | ₹600 |
| Sales | Which product made more profit? | Gift Hamper, ₹800 |
| Policies | How long does a Gift Hamper take? | 2 days. Source: `hamper.txt` |
| Policies | What time can I pick up a Gift Hamper? | The note doesn't specify a pickup time. |

The sales figures and policy notes are sample data. This is a portfolio prototype that runs locally, not a hosted service.

## Demo

[View the original Sales screen](demo.png)
![Gift Shop Sales Assistant showing the most profitable product](demo.png)

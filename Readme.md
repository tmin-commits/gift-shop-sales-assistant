# Gift Shop Sales Assistant

A local Streamlit app that answers questions about a fictional gift shop using Python, CSV data, and the Gemini API.

## How it works

- Python reads `sales.csv` and calculates revenue and profit. It decides the profit winner directly from the numbers, handles ties, and stops the comparison if a cost is missing.
- Gemini answers questions about units sold using the rows supplied to it.
- Streamlit displays both types of answers in the browser.

## Run locally on macOS

1. From the project folder, create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python3 -m pip install -r requirements.txt
   ```

2. Save your own Gemini API key in macOS Keychain Access. Use `gift-shop-gemini` as the item name and `gift-shop-app` as the account name. Never put the key in the repository.
3. Start the app:

   ```bash
   python3 -m streamlit run web_app.py --server.address 127.0.0.1
   ```

## Example checks

- **How many Photo Magazines sold?** → 8 units.
- **Which product made more profit?** → Gift Hamper, ₹800.
- **Same profit question with Gift Hamper's cost blank** → Cannot compare; Gift Hamper cost is missing.

The dataset is synthetic. This is a local portfolio prototype, not a hosted service.
## Demo
![Gift Shop Sales Assistant showing the most profitable product](demo.png)
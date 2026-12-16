import streamlit as st
from sales_logic import ask_gemini, profit_winner
from sales_logic import ask_gemini, profit_winner, get_product_profit
from policy_logic import retrieve_policy

st.title("Gift Shop Sales Assistant")
mode = st.radio("Question type", ["Sales", "Policies"])
question = st.text_input("Ask about sales")

if st.button("Ask") and question.strip():
    q = question.lower()
    if mode == "Policies":
        result = retrieve_policy(question)
        if result is None:
            st.write("No matching policy found.")
        else:
            filename, note = result
            st.write(f"Source: {filename}")
            st.write(ask_gemini(question, policy_note=note))
    elif "profit" in q and any(w in q for w in ("more", "most", "higher", "highest", "compare")):
        st.write(profit_winner())
    elif "profit" in q and ("photo magazine" in q or "gift hamper" in q):
        if "gift hamper" in q:
            product = "Gift Hamper"
        else:
            product = "Photo Magazine"

        amount = get_product_profit(product)
        if amount is None:
            st.write(f"{product} profit is unavailable.")
        else:
            st.write(f"{product} profit: ₹{amount}")
    else:
        st.write(ask_gemini(question))

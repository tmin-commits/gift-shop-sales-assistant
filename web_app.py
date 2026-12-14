import streamlit as st
from sales_logic import ask_gemini, profit_winner

st.title("Gift Shop Sales Assistant")
question = st.text_input("Ask about sales")

if st.button("Ask") and question.strip():
    q = question.lower()
    if "profit" in q and any(w in q for w in ("more", "most", "higher", "highest", "compare")):
        st.write(profit_winner())
    else:
        st.write(ask_gemini(question))
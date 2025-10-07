# app.py

import streamlit as st
from agent_executor import run_agent_query

st.set_page_config(page_title="CSV Reasoning Agent", layout="centered")
st.title("🧠 CSV Reasoning Agent with LangChain")
st.markdown("Ask your natural language queries about the **Global Superstore** dataset.")

query = st.text_input("Enter your query")

if query:
    with st.spinner("Reasoning with tools..."):
        response = run_agent_query(query)
        st.success("✅ Response generated")
        st.write(response)

        # Show saved chart if generated
        if "sales_by_state.png" in response:
            st.image("data/sales_by_state.png", caption="Sales by State", use_column_width=True)

import streamlit as st

st.set_page_config(page_title="Factory and supplier monitor", layout="wide")
st.title("Factory and supplier monitor")
st.caption("Simulated data, not from any real factory or supplier.")
hours = st.slider("Hours a printer ran this week", 0, 140, 105)
st.metric("Availability", f"{hours / 140:.0%}", help="Hours run out of 140 scheduled.")

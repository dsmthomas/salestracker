import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

# 1. Page Config (Theme)
st.set_page_config(page_title="Sales Tracker", layout="wide")

# 2. Connect to Google Sheets
url = "https://docs.google.com/spreadsheets/d/1464WHFuNyXf2ATNIPyZn_ErHn0r5F0maPd3GIkkXN0g/edit?usp=sharing"
conn = st.connection("gsheets", type=GSheetsConnection)
df = conn.read(spreadsheet=url)

# 3. Top KPI Row (The Cards)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total GSV", f"£{df['GSV'].sum():,.2f}")
col2.metric("Handset GSV New", "£0.00") # You'd add logic here
col3.metric("Attach Rate", "0%")
col4.metric("Active Advisors", len(df['Advisor'].unique()))

# 4. Input Section (The "Record Sale" form)
with st.expander("➕ Record Sale / Non-Sale", expanded=True):
    with st.form("sales_form"):
        advisor = st.selectbox("Advisor", ["Darren Thomas", "Laura Shuttle"])
        record_type = st.radio("Record Type", ["Sale", "Non-Sale"], horizontal=True)
        
        # Grid of buttons (Simplified as a Selectbox for Streamlit)
        product = st.selectbox("Product", ["Handset New", "Handset Upgrade", "Watches", "SIM Only"])
        
        submitted = st.form_submit_button("Record")
        if submitted:
            st.success(f"Sale recorded for {advisor}!")

            # Logic to update Google Sheet goes here

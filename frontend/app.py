import streamlit as st
from add_update_tab import add_update
from analytics_ui import analytics_tab

API_URL="http://localhost:8000"


st.title("Expense Management System")

tab1,tab2=st.tabs(["Add/Update","Analytics"])

with tab1:
    add_update()
with tab2:
    analytics_tab()




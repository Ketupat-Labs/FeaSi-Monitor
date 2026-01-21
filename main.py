import streamlit as st
from data_manager import initialize_data
from styling import load_css
from dashboard import render_dashboard
from inputs import render_inputs
from views_reports import render_reports

# Page Config
st.set_page_config(
    page_title="FeaSi Monitor DXP",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize
initialize_data()
load_css()

# Sidebar Navigation
with st.sidebar:
    st.image("https://ui-avatars.com/api/?name=F+M&background=0D8ABC&color=fff&size=128", width=80)
    st.title("FeaSi Monitor")
    st.markdown("Concept Prototype v0.1")
    
    selected_page = st.radio("Navigate", ["Dashboard", "Data Input", "Reports"], label_visibility="collapsed")
    
    st.markdown("---")
    st.markdown("**System Status**")
    st.success("Core Systems Online")
    st.info("Last Sync: Just now")

# Routing
if selected_page == "Dashboard":
    render_dashboard()
elif selected_page == "Data Input":
    render_inputs()
elif selected_page == "Reports":
    render_reports()

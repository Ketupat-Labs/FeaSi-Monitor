import streamlit as st

def load_css():
    st.markdown("""
        <style>
        /* Main Container */
        .main {
            background-color: #f8f9fa;
        }
        
        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #ffffff;
            border-right: 1px solid #e9ecef;
            color: #212529;
        }
        
        [data-testid="stSidebar"] * {
            color: #212529 !important;
        }
        
        /* Metric Cards */
        [data-testid="stMetricValue"] {
            font-size: 24px;
            font-weight: 700;
        }
        
        .metric-card {
            background-color: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            margin-bottom: 20px;
            border: 1px solid #f0f0f0;
        }
        
        /* Headings */
        h1, h2, h3 {
            font-family: 'Inter', sans-serif;
            color: #1a1a1a;
        }
        
        h1 {
            font-weight: 800;
            letter-spacing: -0.5px;
        }
        
        /* Tables */
        [data-testid="stDataFrame"] {
            border-radius: 10px;
            overflow: hidden;
            border: 1px solid #f0f0f0;
        }
        
        /* Buttons */
        [data-testid="stBaseButton-secondary"] {
            background-color: white;
            border: 1px solid #e0e0e0;
            color: #333;
            border-radius: 6px;
        }
        
        [data-testid="stBaseButton-secondary"]:hover {
            border-color: #333;
            color: #333;
        }
        
        .stat-positive { color: #28a745; }
        .stat-negative { color: #dc3545; }
        .stat-neutral { color: #6c757d; }
        
        </style>
    """, unsafe_allow_html=True)

def metric_card(label, value, delta=None, prefix="", suffix=""):
    """Custom metric card using HTML/CSS for cleaner look"""
    delta_html = ""
    if delta is not None:
        color = "#28a745" if delta >= 0 else "#dc3545"
        icon = "↑" if delta >= 0 else "↓"
        delta_html = f'<span style="color: {color}; font-size: 14px; margin-left: 8px;">{icon} {abs(delta):.1f}%</span>'
    
    formatted_value = f"{prefix}{value:,.0f}{suffix}"
    
    html = f"""
    <div class="metric-card">
        <div style="color: #6c757d; font-size: 14px; font-weight: 500; margin-bottom: 5px;">{label}</div>
        <div style="color: #1a1a1a; font-size: 28px; font-weight: 700;">
            {formatted_value}
            {delta_html}
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

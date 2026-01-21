import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from data_manager import calculate_kpis, get_projects, get_revenue_data, get_cost_data
from styling import metric_card

def render_dashboard():
    # Header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("Project Performance Dashboard")
    with col2:
        projects = ['All'] + get_projects()
        selected_project = st.selectbox("Filter Project", projects)

    # KPIs
    kpis = calculate_kpis(selected_project)
    
    # Calculate variances for deltas (Actual vs FeaSi)
    # Revenue: Higher Actual is Good (+). Cost: Lower Actual is Good (+).
    rev_delta = ((kpis['revenue']['actual'] - kpis['revenue']['feasi']) / kpis['revenue']['feasi'] * 100) if kpis['revenue']['feasi'] else 0
    cost_delta = ((kpis['costs']['feasi'] - kpis['costs']['actual']) / kpis['costs']['feasi'] * 100) if kpis['costs']['feasi'] else 0 # Inverted for cost
    profit_delta = ((kpis['profit']['actual'] - kpis['profit']['feasi']) / kpis['profit']['feasi'] * 100) if kpis['profit']['feasi'] else 0

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        metric_card("Total Revenue (Actual)", kpis['revenue']['actual'], rev_delta, prefix="$")
    with m2:
        metric_card("Total Costs (Actual)", kpis['costs']['actual'], cost_delta, prefix="$")
    with m3:
        metric_card("Net Profit", kpis['profit']['actual'], profit_delta, prefix="$")
    with m4:
        metric_card("Net Margin", kpis['margin']['actual'], suffix="%")

    # Charts
    st.markdown("---")
    
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("Revenue vs Cost (FeaSi vs Actual)")
        
        categories = ['Revenue', 'Costs', 'Profit']
        feasi_vals = [kpis['revenue']['feasi'], kpis['costs']['feasi'], kpis['profit']['feasi']]
        actual_vals = [kpis['revenue']['actual'], kpis['costs']['actual'], kpis['profit']['actual']]
        
        fig = go.Figure(data=[
            go.Bar(name='FeaSi Budget', x=categories, y=feasi_vals, marker_color='#6c757d'),
            go.Bar(name='Actual', x=categories, y=actual_vals, marker_color='#007bff')
        ])
        fig.update_layout(barmode='group', height=400, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.subheader("Cost Breakdown")
        cost_df = get_cost_data()
        if selected_project != 'All':
            cost_df = cost_df[cost_df['Project'] == selected_project]
        
        # Aggregate by category
        cost_agg = cost_df.groupby('Category')['Actual_Cost'].sum().reset_index()
        
        fig2 = px.pie(cost_agg, values='Actual_Cost', names='Category', hole=0.6,
                        color_discrete_sequence=px.colors.sequential.Bluyl)
        fig2.update_layout(height=400)
        st.plotly_chart(fig2, use_container_width=True)

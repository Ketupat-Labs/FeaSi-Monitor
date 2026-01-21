import streamlit as st
import pandas as pd
from data_manager import get_projects, get_revenue_data, get_cost_data

def render_reports():
    st.title("Financial Reports")
    
    projects = ['All'] + get_projects()
    col1, col2 = st.columns(2)
    with col1:
        selected_project = st.selectbox("Project", projects, key='report_proj')
    with col2:
        report_type = st.radio("Report Type", ["Summary P&L", "Detailed Variance"], horizontal=True)

    rev_df = get_revenue_data()
    cost_df = get_cost_data()

    if selected_project != 'All':
        rev_df = rev_df[rev_df['Project'] == selected_project]
        cost_df = cost_df[cost_df['Project'] == selected_project]

    if report_type == "Summary P&L":
        st.subheader("Profit & Loss Statement")
        
        # Calculate totals
        total_rev = rev_df['Actual_Revenue'].sum()
        total_cost = cost_df['Actual_Cost'].sum()
        gross_profit = total_rev - total_cost
        margin = (gross_profit / total_rev * 100) if total_rev else 0
        
        pnl_data = {
            'Line Item': ['Total Revenue', 'Total Development Costs', 'Gross Profit', 'Margin %'],
            'Amount': [total_rev, total_cost, gross_profit, margin]
        }
        pnl_df = pd.DataFrame(pnl_data)
        
        st.dataframe(pnl_df.style.format({
            'Amount': lambda x: f"${x:,.2f}" if x > 100 else f"{x:.1f}%"
        }), use_container_width=True)

    else:
        st.subheader("Detailed Variance Analysis")
        
        st.markdown("### Revenue Variances")
        rev_df['Variance'] = rev_df['Actual_Revenue'] - rev_df['FeaSi_Budget']
        rev_df['Variance %'] = (rev_df['Variance'] / rev_df['FeaSi_Budget'] * 100).fillna(0)
        
        def color_variance(val):
            color = 'red' if val < 0 else 'green'
            return f'color: {color}'
            
        st.dataframe(rev_df.style.map(color_variance, subset=['Variance', 'Variance %'])
                     .format({'FeaSi_Budget': '${:,.0f}', 'Actual_Revenue': '${:,.0f}', 'Variance': '${:,.0f}', 'Variance %': '{:.1f}%'}),
                     use_container_width=True)

        st.markdown("### Cost Variances")
        cost_df['Variance'] = cost_df['FeaSi_Budget'] - cost_df['Actual_Cost'] # Positive means under budget (good)
        cost_df['Variance %'] = (cost_df['Variance'] / cost_df['FeaSi_Budget'] * 100).fillna(0)
        
        st.dataframe(cost_df.style.map(color_variance, subset=['Variance', 'Variance %'])
                     .format({'FeaSi_Budget': '${:,.0f}', 'Actual_Cost': '${:,.0f}', 'Variance': '${:,.0f}', 'Variance %': '{:.1f}%'}), 
                     use_container_width=True)

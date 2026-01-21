import pandas as pd
import streamlit as st
import numpy as np

def initialize_data():
    """Initializes session state with mock data if not present."""
    if 'data_initialized' not in st.session_state:
        # Mock Project Data
        projects = ['Vista Heights', 'River Valley Eco', 'Urban Hub Central', 'Lakeside Manor']
        
        # Mock Revenue Stream
        revenue_data = {
            'Project': projects * 3,
            'Category': ['Residential Sales'] * 4 + ['Commercial Leasing'] * 4 + ['Parking Fees'] * 4,
            'FeaSi_Budget': [50000000, 30000000, 75000000, 20000000] + [1200000, 800000, 2500000, 500000] + [200000, 150000, 500000, 100000],
            'Actual_Revenue': [45000000, 15000000, 78000000, 5000000] + [1000000, 400000, 2200000, 100000] + [180000, 120000, 480000, 20000],
        }
        
        # Mock Cost Stream
        cost_data = {
            'Project': projects * 3,
            'Category': ['Land Acquisition'] * 4 + ['Construction'] * 4 + ['Marketing'] * 4,
            'FeaSi_Budget': [10000000, 8000000, 25000000, 5000000] + [25000000, 15000000, 35000000, 10000000] + [1000000, 500000, 2000000, 400000],
            'Actual_Cost': [10000000, 8200000, 25000000, 5000000] + [22000000, 16500000, 34000000, 8000000] + [900000, 600000, 1800000, 350000],
        }
        
        st.session_state['df_revenue'] = pd.DataFrame(revenue_data)
        st.session_state['df_costs'] = pd.DataFrame(cost_data)
        st.session_state['projects'] = projects
        st.session_state['data_initialized'] = True

def get_revenue_data():
    return st.session_state['df_revenue']

def get_cost_data():
    return st.session_state['df_costs']

def get_projects():
    return st.session_state['projects']

def add_project(project_name):
    if project_name and project_name not in st.session_state['projects']:
        st.session_state['projects'].append(project_name)

def delete_project(project_name):
    if project_name in st.session_state['projects']:
        st.session_state['projects'].remove(project_name)
        
        # Also remove associated data
        df_rev = st.session_state['df_revenue']
        st.session_state['df_revenue'] = df_rev[df_rev['Project'] != project_name]
        
        df_cost = st.session_state['df_costs']
        st.session_state['df_costs'] = df_cost[df_cost['Project'] != project_name]


def update_revenue(project, category, actual_amount, feasi_budget=None):
    df = st.session_state['df_revenue']
    idx = (df['Project'] == project) & (df['Category'] == category)
    if idx.any():
        df.loc[idx, 'Actual_Revenue'] = actual_amount
        if feasi_budget is not None:
             df.loc[idx, 'FeaSi_Budget'] = feasi_budget
    else:
        new_row = {
            'Project': project, 
            'Category': category,
            'FeaSi_Budget': feasi_budget if feasi_budget is not None else 0, 
            'Actual_Revenue': actual_amount
        }
        st.session_state['df_revenue'] = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

def update_cost(project, category, actual_amount, feasi_budget=None):
    df = st.session_state['df_costs']
    idx = (df['Project'] == project) & (df['Category'] == category)
    if idx.any():
        df.loc[idx, 'Actual_Cost'] = actual_amount
        if feasi_budget is not None:
             df.loc[idx, 'FeaSi_Budget'] = feasi_budget
    else:
         new_row = {
            'Project': project, 
            'Category': category,
            'FeaSi_Budget': feasi_budget if feasi_budget is not None else 0, 
            'Actual_Cost': actual_amount
        }
         st.session_state['df_costs'] = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

def calculate_kpis(project_filter=None):
    rev = st.session_state['df_revenue']
    cost = st.session_state['df_costs']
    
    if project_filter and project_filter != 'All':
        rev = rev[rev['Project'] == project_filter]
        cost = cost[cost['Project'] == project_filter]
        
    total_rev_feasi = rev['FeaSi_Budget'].sum()
    total_rev_actual = rev['Actual_Revenue'].sum()
    
    total_cost_feasi = cost['FeaSi_Budget'].sum()
    total_cost_actual = cost['Actual_Cost'].sum()
    
    profit_feasi = total_rev_feasi - total_cost_feasi
    profit_actual = total_rev_actual - total_cost_actual
    
    margin_feasi = (profit_feasi / total_rev_feasi * 100) if total_rev_feasi else 0
    margin_actual = (profit_actual / total_rev_actual * 100) if total_rev_actual else 0
    
    return {
        'revenue': {'feasi': total_rev_feasi, 'actual': total_rev_actual},
        'costs': {'feasi': total_cost_feasi, 'actual': total_cost_actual},
        'profit': {'feasi': profit_feasi, 'actual': profit_actual},
        'margin': {'feasi': margin_feasi, 'actual': margin_actual}
    }

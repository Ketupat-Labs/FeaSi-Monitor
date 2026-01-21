import streamlit as st
import pandas as pd
from data_manager import get_projects, update_revenue, update_cost, get_revenue_data, get_cost_data, add_project, delete_project

def render_inputs():
    st.title("Data Input & Updates")
    st.markdown("Update project financials for the current period.")

    # Section to Manage Projects
    with st.expander("⚙️ Manage Projects (Add / Delete)"):
        col_add, col_del = st.columns(2)
        
        with col_add:
            st.subheader("Add Project")
            new_proj_name = st.text_input("New Project Name", placeholder="e.g., Skyline Tower Phase 1")
            if st.button("Create Project", key="btn_create"):
                if new_proj_name:
                    add_project(new_proj_name)
                    st.success(f"Project '{new_proj_name}' created!")
                    st.rerun()
                else:
                    st.error("Please enter a project name.")

        with col_del:
            st.subheader("Delete Project")
            projects_to_del = get_projects()
            del_proj_name = st.selectbox("Select Project to Delete", projects_to_del, key="del_select")
            if st.button("Delete Project", type="secondary", key="btn_delete"):
                if del_proj_name:
                    delete_project(del_proj_name)
                    st.warning(f"Project '{del_proj_name}' deleted!")
                    st.rerun()

    projects = get_projects()
    if not projects:
        st.info("No projects available. Create one above.")
        return

    selected_project = st.selectbox("Select Project", projects)

    tab1, tab2 = st.tabs(["Revenue Updates", "Cost Updates"])

    with tab1:
        st.subheader("Revenue Streams")
        rev_df = get_revenue_data()
        project_rev = rev_df[rev_df['Project'] == selected_project]
        
        # Display current data for reference
        st.dataframe(project_rev, use_container_width=True, hide_index=True)
        
        cols = st.columns(2)
        with cols[0]:
            cat_options = ['Residential Sales', 'Commercial Leasing', 'Parking Fees', 'Other']
            cat_choice = st.selectbox("Revenue Category", cat_options, key='rev_cat_select')
            
            if cat_choice == 'Other':
                category = st.text_input("Custom Category Name", key='rev_cat_custom')
            else:
                category = cat_choice
                
        with cols[1]:
            # Get current values if they exist
            curr_row = project_rev[project_rev['Category'] == category] if category else pd.DataFrame()
            curr_actual = float(curr_row['Actual_Revenue'].sum()) if not curr_row.empty else 0.0
            curr_budget = float(curr_row['FeaSi_Budget'].sum()) if not curr_row.empty else 0.0
            
            amount = st.number_input("Actual Revenue (YTD)", value=curr_actual, key='rev_amt')
            budget = st.number_input("FeaSi Budget (Total)", value=curr_budget, key='rev_budget', help="Update the feasibility budget if needed")
            
        if st.button("Update Revenue", type="primary"):
            if category:
                update_revenue(selected_project, category, amount, budget)
                st.success(f"Updated Revenue for {category}")
                st.rerun()
            else:
                st.error("Please specify a category.")

    with tab2:
        st.subheader("Development Costs")
        cost_df = get_cost_data()
        project_cost = cost_df[cost_df['Project'] == selected_project]
        
        st.dataframe(project_cost, use_container_width=True, hide_index=True)
        
        cols = st.columns(2)
        with cols[0]:
            cost_cat_options = ['Land Acquisition', 'Construction', 'Marketing', 'Consultants', 'Financing', 'Other']
            cost_cat_choice = st.selectbox("Cost Category", cost_cat_options, key='cost_cat_select')
            
            if cost_cat_choice == 'Other':
                cost_cat = st.text_input("Custom Cost Category", key='cost_cat_custom')
            else:
                cost_cat = cost_cat_choice
                
        with cols[1]:
            curr_row_cost = project_cost[project_cost['Category'] == cost_cat] if cost_cat else pd.DataFrame()
            curr_actual_cost = float(curr_row_cost['Actual_Cost'].sum()) if not curr_row_cost.empty else 0.0
            curr_budget_cost = float(curr_row_cost['FeaSi_Budget'].sum()) if not curr_row_cost.empty else 0.0
            
            cost_amount = st.number_input("Actual Cost (YTD)", value=curr_actual_cost, key='cost_amt')
            cost_budget = st.number_input("FeaSi Budget (Total)", value=curr_budget_cost, key='cost_budget')
            
        if st.button("Update Cost", type="primary"):
            if cost_cat:
                update_cost(selected_project, cost_cat, cost_amount, cost_budget)
                st.success(f"Updated Cost for {cost_cat}")
                st.rerun()
            else:
                st.error("Please specify a category.")

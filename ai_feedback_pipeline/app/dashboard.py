# app/dashboard.py
import os
import pandas as pd
import streamlit as st
from sqlalchemy import create_engine

# 1. Page Configuration & Layout
st.set_page_config(
    page_title="Operational Customer Analytics",
    page_icon="|l|",
    layout="wide"
)

st.title("📊 AI-Powered Operational & Support Analytics Pipeline")
st.markdown("---")

# 2. Database Validation & Connection
db_path = "database/analytics.db"

if not os.path.exists(db_path):
    st.error(f"❌ Error: Database file not found at `{db_path}`. Please run `python app/pipeline.py` first to process data!")
else:
    # Initialize connection to the SQLite data warehouse
    engine = create_engine(f"sqlite:///{db_path}")
    df = pd.read_sql("SELECT * FROM enriched_feedback", con=engine)

    # 3. Core Business KPI Scorecards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Total Tickets Processed", value=len(df))
        
    with col2:
        high_urgency_count = len(df[df['urgency'].str.lower() == 'high'])
        # Highlight high-priority incidents
        st.metric(label="High Urgency Alerts 🚨", value=high_urgency_count)
        
    with col3:
        if not df.empty:
            top_category = df['category'].mode()[0]
        else:
            top_category = "N/A"
        st.metric(label="Primary Operational Bottleneck", value=top_category)

    st.markdown("---")

    # 4. Data Visualizations Section
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("📁 Ticket Volumes by Category")
        category_counts = df['category'].value_counts()
        st.bar_chart(category_counts, color="#2E86C1")

    with col_right:
        st.subheader("⚡ Priority Distribution Level")
        urgency_counts = df['urgency'].value_counts()
        # Ensure clear logical ordering for priority indices
        ordered_urgency = pd.Series(0, index=['Low', 'Medium', 'High'])
        for val in urgency_counts.index:
            if val in ordered_urgency.index:
                ordered_urgency[val] = urgency_counts[val]
        st.line_chart(ordered_urgency, color="#E74C3C")

    st.markdown("---")

    # 5. Granular Data Explorer (SQL Table Mirror)
    st.subheader("📋 Enriched Data Warehouse Explorer (SQL Ingestion Layer)")
    
    # Text-search filtering option for interactive exploration
    search_query = st.text_input("🔍 Filter records by customer message text keywords:")
    if search_query:
        display_df = df[df['raw_text'].str.contains(search_query, case=False, na=False)]
    else:
        display_df = df

    st.dataframe(
        display_df[['ticket_id', 'customer_id', 'timestamp', 'category', 'urgency', 'raw_text']],
        use_container_width=True,
        hide_index=True
    )

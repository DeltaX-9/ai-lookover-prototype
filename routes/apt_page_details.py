import streamlit as st
import pandas as pd
import json
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
from datetime import datetime, timedelta
from api.backend import get_apt_details 

# Set page config
st.set_page_config(
    page_title="Cyber Threat Intelligence Dashboard",
    page_icon="🛡️",
    layout="wide"
)

def load_data():
    with open('paste.txt', 'r') as file:
        data = json.load(file)
        # Add created_at field for temporal analysis
        for item in data:
            # Strip whitespace from date string
            item['created_at'] = item.get('created_at', '2024-05-03').strip()
    return data

def get_threat_categories(data):
    categories = [item.get('exploratory_threat_analysis', {}).get('threat_analysis', {}).get('primary_category') 
                 for item in data]
    return [cat for cat in categories if cat]

def get_confidence_scores(data):
    scores = [item.get('exploratory_threat_analysis', {}).get('confidence_score') 
             for item in data]
    return [score for score in scores if score]

def get_keywords_frequency(data):
    keywords = []
    for item in data:
        keywords.extend(item.get('content', {}).get('keywords', []))
    return Counter(keywords)

def get_iocs(data):
    all_iocs = []
    for item in data:
        iocs = item.get('exploratory_threat_analysis', {}).get('iocs', {})
        for ioc_type, values in iocs.items():
            for value in values:
                all_iocs.append({
                    'type': ioc_type,
                    'value': value,
                    'date': item['created_at']
                })
    return pd.DataFrame(all_iocs)

def create_temporal_analysis(data):
    # Convert data to pandas DataFrame for temporal analysis
    df = pd.DataFrame([{
        'date': item['created_at'].strip(),  # Strip whitespace from dates
        'category': item.get('exploratory_threat_analysis', {}).get('threat_analysis', {}).get('primary_category'),
        'confidence': item.get('exploratory_threat_analysis', {}).get('confidence_score')
    } for item in data])
    
    # Parse dates with flexible format
    df['date'] = pd.to_datetime(df['date'], format='mixed')
    return df

st.title("🛡️ Cyber Threat Intelligence Dashboard")
st.markdown("---")

try:
    # Load data
    data = get_apt_details()
    temporal_df = create_temporal_analysis(data)

    # Create tabs for different views
    tab1, tab2 = st.tabs(["Overview", "Temporal Analysis"])

    with tab1:
        # Create three columns for metrics
        col1, col2, col3, col4 = st.columns(4)

        # Display key metrics
        with col1:
            st.metric("Total Threats", len(data))
        
        confidence_scores = get_confidence_scores(data)
        with col2:
            st.metric("Average Confidence", f"{sum(confidence_scores)/len(confidence_scores):.1f}%")
        
        keywords = get_keywords_frequency(data)
        with col3:
            st.metric("Unique Keywords", len(keywords))
        
        categories = get_threat_categories(data)
        with col4:
            st.metric("Threat Categories", len(set(categories)))

        # Create two columns for charts
        col_left, col_right = st.columns(2)

        with col_left:
            st.subheader("Threat Categories Distribution")
            category_counts = Counter(categories)
            fig = px.pie(
                values=list(category_counts.values()),
                names=list(category_counts.keys()),
                title="Threat Categories Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)

        with col_right:
            st.subheader("Top 10 Keywords")
            top_keywords = dict(sorted(keywords.items(), key=lambda x: x[1], reverse=True)[:10])
            fig = px.bar(
                x=list(top_keywords.keys()),
                y=list(top_keywords.values()),
                title="Top 10 Keywords Frequency"
            )
            fig.update_layout(xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.subheader("Temporal Analysis of Threats")
        
        # Create date range selector
        date_range = st.date_input(
            "Select Date Range",
            value=(temporal_df['date'].min(), temporal_df['date'].max()),
            min_value=temporal_df['date'].min().date(),
            max_value=temporal_df['date'].max().date()
        )

        # Filter data based on date range
        mask = (temporal_df['date'].dt.date >= date_range[0]) & (temporal_df['date'].dt.date <= date_range[1])
        filtered_df = temporal_df[mask]

        # Daily threat count
        daily_threats = filtered_df.groupby('date').size().reset_index(name='count')
        fig = px.line(
            daily_threats,
            x='date',
            y='count',
            title="Daily Threat Count"
        )
        st.plotly_chart(fig, use_container_width=True)

        # Category distribution over time
        category_time = filtered_df.groupby(['date', 'category']).size().reset_index(name='count')
        fig = px.area(
            category_time,
            x='date',
            y='count',
            color='category',
            title="Threat Categories Over Time"
        )
        st.plotly_chart(fig, use_container_width=True)

        # Average confidence over time
        confidence_time = filtered_df.groupby('date')['confidence'].mean().reset_index()
        fig = px.line(
            confidence_time,
            x='date',
            y='confidence',
            title="Average Confidence Score Over Time"
        )
        fig.update_layout(yaxis_range=[0, 100])
        st.plotly_chart(fig, use_container_width=True)

    # IOCs Analysis
    st.subheader("Indicators of Compromise (IOCs)")
    iocs_df = get_iocs(data)
    
    # Show IOC type distribution
    ioc_type_counts = iocs_df['type'].value_counts()
    fig = px.bar(
        x=ioc_type_counts.index,
        y=ioc_type_counts.values,
        title="IOC Types Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    # IOCs Table
    st.subheader("IOCs Details")
    ioc_types = st.multiselect(
        "Select IOC Types",
        options=sorted(iocs_df['type'].unique()),
        default=["domain", "md5"]
    )
    
    if ioc_types:
        filtered_iocs = iocs_df[iocs_df['type'].isin(ioc_types)]
        st.dataframe(filtered_iocs, height=400)

    # Summaries
    st.subheader("Threat Summaries")
    for item in data:
        with st.expander(f"Summary: {item['content']['summary'][:100]}..."):
            st.write(item['content']['summary'])
            st.write("**Keywords:**", ", ".join(item['content']['keywords']))
            if 'confidence_score' in item.get('exploratory_threat_analysis', {}):
                st.write(f"**Confidence Score:** {item['exploratory_threat_analysis']['confidence_score']}%")
            st.write(f"**Date:** {item['created_at']}")

except Exception as e:
    st.error(f"An error occurred: {str(e)}")
    st.error("Please check the date format in your data.")
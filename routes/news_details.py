import streamlit as st
st.set_page_config(page_title="New Details", layout="wide", initial_sidebar_state="collapsed")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
from api.backend import get_news_detail
from routes.component.header import render_header

render_header("Details Page")

def safe_get(dict_obj, *keys, default=None):
    """Safely get nested dictionary values"""
    try:
        for key in keys:
            dict_obj = dict_obj[key]
        return dict_obj
    except (KeyError, TypeError):
        return default


query_params = st.query_params
print(query_params)
# Get news data from API
news_data = get_news_detail(query_params["id"] or "abc")["data"][0]


print(news_data)
# Set page config

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px;
        background-color: #f0f2f6;
        color: black;
        border-radius: 04px;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .header-style {
        font-size: 24px;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .alert {
        padding: 10px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .alert-warning {
        background-color: #fff3cd;
        border: 1px solid #ffeeba;
        color: #856404;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.title(news_data["content"]["title"])

# st.subheader(news_data["content"]["title"])

# Basic Information Section
with st.container():
    col1, col2, col3 = st.columns([3,1,1])
    
    with col1:
        summary = safe_get(news_data, "content", "summary")
        if summary:
            st.markdown(f"<b>{summary}</b>", unsafe_allow_html=True)
        else:
            st.warning("No summary available")
        
    with col2:
        pass

    with col3:
        st.subheader("📊 Confidence Score")
        confidence_score = safe_get(news_data, "exploratory_threat_analysis", "confidence_score", default=0)
        
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=confidence_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            gauge={'axis': {'range': [0, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 50], 'color': 'lightgray'},
                        {'range': [50, 75], 'color': 'gray'},
                        {'range': [75, 100], 'color': 'lightblue'}]}))
        fig.update_layout(height=200, margin=dict(l=10, r=10, t=30, b=10))
        st.plotly_chart(fig, use_container_width=True)

# Tabs for different sections
tab1, tab2, tab3, tab4 = st.tabs(["🎯 Threat Analysis", "🔍 IOCs", "🏷️ Keywords & Metadata", "📑 Raw Content"])

# Threat Analysis Tab
with tab1:
    st.subheader("Threat Analysis Details")
    
    # Get threat analysis data
    threat_analysis = safe_get(news_data, "exploratory_threat_analysis", "threat_analysis", default={})
    
    # Display category scores if available
    scores = safe_get(threat_analysis, "category_scores", default={})
    if scores:
        st.subheader("Threat Category Scores")
        fig = px.bar(
            x=list(scores.keys()),
            y=list(scores.values()),
            color=list(scores.values()),
            color_continuous_scale="Viridis",
            labels={'x': 'Category', 'y': 'Score'}
        )
        fig.update_layout(
            title="Threat Category Distribution",
            xaxis_title="Category",
            yaxis_title="Score",
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No threat category scores available")


    # Data
    sectors = ['Power & Energy', 'Government', 'Telecom', 'Healthcare', 'Transport', 'Banking']
    threats = [85, 75, 65, 80, 70, 90]  # Number of recorded attacks (example data)

    # Create bar plot
    plt.figure(figsize=(10, 6))
    plt.bar(sectors, threats, color='skyblue')

    # Customize the plot
    plt.title('Cyber Attacks by Infrastructure Sector')
    plt.xlabel('Sectors')
    plt.ylabel('Number of Attacks')

    # Rotate x-axis labels for better readability
    plt.xticks(rotation=45)

    # Add value labels on top of each bar
    for i, v in enumerate(threats):
        plt.text(i, v + 1, str(v), ha='center')

    # Adjust layout to prevent label cutoff
    plt.tight_layout()

    # Show the plot
    plt.show()
    # Threat Actors
    threat_actors = safe_get(news_data, "exploratory_threat_analysis", "threat_actors", default=[])
    if threat_actors:
        st.subheader("Threat Actors")
        for actor in threat_actors:
            st.markdown(f"🔹 {actor}")
    else:
        st.info("No threat actors found")

    # YARA Matches
    yara_matches = safe_get(news_data, "exploratory_threat_analysis", "yara_matches", default=[])
    if yara_matches:
        st.subheader("YARA Matches")
        for match in yara_matches:
            st.markdown(f"🔹 {match}")
    else:
        st.info("No YARA matches found")
    threat_actors = safe_get(news_data, "exploratory_threat_analysis", "threat_actors", default=[])
    if threat_actors:
        st.subheader("Threat Actors")
        for actor in threat_actors:
            st.markdown(f"🔹 {actor}")
    else:
        st.info("No threat actors found")
    
    # YARA Matches
    yara_matches = safe_get(news_data, "exploratory_threat_analysis", "yara_matches", default=[])
    if yara_matches:
        st.subheader("YARA Matches")
        for match in yara_matches:
            st.markdown(f"🔹 {match}")
    else:
        st.info("No YARA matches found")


        sectors = ['Power & Energy', 'Government', 'Telecom', 'Healthcare', 'Transport', 'Banking']
    threats = [2.5, 42,80, 9, 13, 15]  # Example data
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(sectors, threats, color='skyblue')
    
    # Customize the plot
    ax.set_title('Cyber Attacks by Infrastructure Sector')
    ax.set_xlabel('Sectors')
    ax.set_ylabel('Number of Attacks')
    
    # Rotate x-axis labels
    plt.xticks(rotation=45)
    
    # Add value labels on top of bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom')
    
    # Adjust layout
    plt.tight_layout()
    
    # Display the plot in Streamlit
    st.pyplot(fig)
    
    # Add some interactive elements
    st.sidebar.header('About')
    st.sidebar.write('This visualization shows cyber attacks across different infrastructure sectors.')
    
    # Add data table below graph
    st.subheader('Data Table')
    data_table = {'Sector': sectors, 'Number of Attacks': threats}
    st.dataframe(data_table)

# IOCs Tab
with tab2:
    st.subheader("Indicators of Compromise")
    iocs = safe_get(news_data, "exploratory_threat_analysis", "iocs", default={})
    
    if not iocs:
        st.warning("No IOCs available")
    else:
        # Create tabs for different IOC types
        ioc_tabs = st.tabs(["URLs", "Domains", "Hashes", "IPs"])
        
        with ioc_tabs[0]:
            urls = safe_get(iocs, "url", default=[])
            if urls:
                df_urls = pd.DataFrame(urls, columns=["URL"])
                st.dataframe(df_urls, use_container_width=True)
            else:
                st.info("No URLs found")
                
        with ioc_tabs[1]:
            domains = safe_get(iocs, "domain", default=[])
            if domains:
                df_domains = pd.DataFrame(domains, columns=["Domain"])
                st.dataframe(df_domains, use_container_width=True)
            else:
                st.info("No domains found")
                
        with ioc_tabs[2]:
            cols = st.columns(2)
            with cols[0]:
                st.markdown("**MD5 Hashes**")
                md5_hashes = safe_get(iocs, "md5", default=[])
                if md5_hashes:
                    for hash_value in md5_hashes:
                        st.code(hash_value)
                else:
                    st.info("No MD5 hashes found")
            
            with cols[1]:
                st.markdown("**SHA256 Hashes**")
                sha256_hashes = safe_get(iocs, "sha256", default=[])
                if sha256_hashes:
                    for hash_value in sha256_hashes:
                        st.code(hash_value)
                else:
                    st.info("No SHA256 hashes found")
                    
        with ioc_tabs[3]:
            ipv4_addresses = safe_get(iocs, "ipv4", default=[])
            if ipv4_addresses:
                df_ips = pd.DataFrame(ipv4_addresses, columns=["IP Address"])
                st.dataframe(df_ips, use_container_width=True)
            else:
                st.info("No IP addresses found")

# Keywords & Metadata Tab
with tab3:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Keywords")
        keywords = safe_get(news_data, "content", "keywords", default=[])
        if keywords:
            for keyword in keywords:
                st.markdown(f"🏷️ {keyword}")
        else:
            st.info("No keywords available")
            
    with col2:
        st.subheader("Metadata")
        metadata = safe_get(news_data, "metadata", default={})
        if metadata:
            st.json(metadata)
        else:
            st.info("No metadata available")

# Raw Content Tab
with tab4:
    st.subheader("Raw Text Content")
    raw_text = safe_get(news_data, "raw_text")
    if raw_text:
        with st.expander("Show Raw Text", expanded=False):
            st.text(raw_text)
    else:
        st.warning("No raw text content available")
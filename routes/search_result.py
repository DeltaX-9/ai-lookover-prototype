import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# Custom CSS to style the UI
st.markdown("""
<style>
    .stApp {
        max-width: 1200px;
        margin: 0 auto;
    }
    .search-container {
        display: flex;
        align-items: center;
        margin-bottom: 20px;
    }
    .search-icon {
        font-size: 24px;
        margin-right: 10px;
    }
    .search-input {
        flex-grow: 1;
    }
    .category-filter {
        display: flex;
        flex-direction: column;
        margin-bottom: 20px;
    }
    .date-filter {
        display: flex;
        flex-direction: column;
        margin-bottom: 20px;
    }
    .result-item {
        border: 1px solid #ddd;
        padding: 10px;
        margin-bottom: 10px;
        border-radius: 5px;
    }
    .result-title {
        color: #1a0dab;
        font-weight: bold;
        text-decoration: none;
    }
    .result-url {
        color: #006621;
        font-size: 12px;
    }
    .result-date {
        color: #666;
        font-size: 12px;
    }
    .action-buttons {
        display: flex;
        justify-content: flex-end;
    }
    .action-button {
        background: none;
        border: none;
        cursor: pointer;
        margin-left: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Main layout
st.markdown('<div class="search-container">', unsafe_allow_html=True)
st.markdown('<span class="search-icon">🔍</span>', unsafe_allow_html=True)
query = st.text_input("", value="aCyber news India", key="search_input")
st.markdown('</div>', unsafe_allow_html=True)

# Sidebar for filters
with st.sidebar:
    st.markdown("### Category")
    categories = ["All", "Company", "News", "Paper", "Tweet", "Blog post"]
    for category in categories:
        st.checkbox(category, value=category == "All")
    
    st.markdown("### Publish date")
    date_options = ["Past day", "Past week", "Past month", "Past year", "Any time"]
    selected_date = st.radio("", date_options, index=4)
    
    st.markdown("### Domain filter")
    st.text_input("Enter domain")
    
    st.markdown("### Phrase filter")
    st.text_input("Enter phrase")
    
    st.markdown("### Number of results")
    st.slider("", min_value=10, max_value=100, value=30, step=10)

# Mock data for search results
results = [
    {
        "title": "India is no superpower in Cyberspace, claims Harvard report",
        "url": "indiatoday.in/diu/story/india-is-no-superpower-in-cyberspace-claims-harvard-report-1724327-2020-09-22",
        "date": "About 4 years ago",
        "source": "indiatoday.in"
    },
    {
        "title": "VPN Providers Flee India as a New Data Law Takes Hold",
        "url": "wired.com/story/vpn-firms-flee-india-data-collection-law",
        "date": "About 2 years ago",
        "source": "wired.com"
    },
    {
        "title": "'A tool of political control': how India became the world leader in internet blackouts",
        "url": "theguardian.com/world/2023/sep/25/a-tool-of-political-control-how-india-became-the-world-leader-in-internet-blackouts",
        "date": "About 1 year ago",
        "source": "theguardian.com"
    },
    {
        "title": "India to train 5000 'Cyber Commandos'",
        "url": "theregister.com/2024/09/11/india_cyber_commandos",
        "date": "15 days ago",
        "source": "theregister.com"
    },
    {
        "title": "India saw 18 million cyber attacks in first quarter of 2022: Google's Royal Hansen",
        "url": "moneycontrol.com/news/business/india-saw-18-million-cyber-attacks-in-first-quarter-of-2022-google-executive-royal-hansen-9084911.html",
        "date": "About 2 years ago",
        "source": "moneycontrol.com"
    }
]

# Display search results
for result in results:
    st.markdown(f"""
    <div class="result-item">
        <a href="{result['url']}" class="result-title">{result['title']}</a><br>
        <span class="result-url">{result['source']}</span> · <span class="result-date">{result['date']}</span>
        <div class="action-buttons">
            <button class="action-button">🕒</button>
            <button class="action-button">💬</button>
            <button class="action-button">🔍</button>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Add EXA search button
st.markdown("""
<div style="position: fixed; bottom: 20px; left: 20px;">
    <button style="background-color: #4285f4; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer;">
        ADD EXA SEARCH IN YOUR APP
    </button>
</div>
""", unsafe_allow_html=True)
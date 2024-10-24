import streamlit as st
from routes.component.google_analytics import run_google_analytics
from streamlit_theme import st_theme
from routes.component.news_card import render_news_card
from routes.component.header import render_header
from api.backend import news_feed_index_search_api, get_last_scrap_time
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import pytz

# Page configuration
st.set_page_config(
    page_title="Cyber Incident News Feed | Digital Fortress",
    page_icon="🏂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Run Google Analytics
run_google_analytics()

# Custom CSS for toast notifications
st.markdown(
    """
    <style>
    [data-testid="stToast"] {
        color: white;
        border-radius: 10px;
        padding: 10px;
        font-size: 1.2em;
        border: 1px solid white;
    }
    /* Style the toast content */
    [data-testid="stToast"] > div {
        color: white;
    }
    /* Style the toast close button */
    [data-testid="stToast"] button[kind="header"] {
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Theme setup
current_theme_base = st_theme()
current_theme = current_theme_base["base"] if current_theme_base else "light"
st.session_state.current_theme = current_theme

# Initialize session state variables
if 'current_page' not in st.session_state:
    st.session_state.current_page = 1
if 'search_query' not in st.session_state:
    st.session_state.search_query = ""
if 'news_data' not in st.session_state:
    st.session_state.news_data = None
if 'last_search_params' not in st.session_state:
    st.session_state.last_search_params = None
if 'only_india' not in st.session_state:
    st.session_state.only_india = False

ITEMS_PER_PAGE = 5

def fetch_news_data(search_query, page, only_india=False):
    """Fetch news data only if search parameters have changed"""
    current_params = {
        "query": search_query,
        "page": page,
        "only_india": only_india
    }
    
    # Only fetch if parameters have changed or no data exists
    if (st.session_state.last_search_params != current_params or 
        st.session_state.news_data is None):
        
        params = {
            "query": "" if search_query == "" else search_query,
            "size": ITEMS_PER_PAGE,
            "skip": (page - 1) * ITEMS_PER_PAGE,
        }
        
        st.session_state.news_data = news_feed_index_search_api(params, only_india)
        st.session_state.last_search_params = current_params
    
    return st.session_state.news_data

def format_timestamp(timestamp_str):
    """Format UTC timestamp to IST with proper suffixes"""
    utc_time = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
    ist_tz = pytz.timezone('Asia/Kolkata')
    ist_time = utc_time.astimezone(ist_tz)
    
    formatted_time = ist_time.strftime("%B %d, %Y, %I:%M:%S %p").replace(' 0', ' ')
    day = ist_time.day
    suffix = "th" if 4 <= day <= 20 or 24 <= day <= 30 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    return formatted_time.replace(f" {day},", f" {day}{suffix},")

def handle_india_toggle():
    """Handle state changes when India toggle is switched"""
    st.session_state.news_data = None  # Force data refresh
    st.session_state.current_page = 1  # Reset to first page
    # Remove st.rerun() from here
    
# Render header and title
render_header("News Feed")
st.title("Cyber Incident News Feed 📰")
st.write("\n\n")

# Create two-column layout
col1, col2 = st.columns([2, 1])

with col1:
    col3, col4 = st.columns([2, 1])
    
    # News feed header and last scrap time
    with col3:
        st.markdown("**Stay updated with the latest cybersecurity news and incidents.**")
        last_scrap_time = get_last_scrap_time()
        formatted_time = format_timestamp(last_scrap_time['timestamp'])
        st.markdown(f"Last updated at: **{formatted_time}**")

        # Add toggle with on_change callback
        only_india_on = st.toggle(
            "Show only India Cyber News",
            value=st.session_state.only_india,
            on_change=handle_india_toggle,
            key="india_toggle"
        )

        # Update session state and trigger rerun after the toggle
        if only_india_on != st.session_state.only_india:
            st.session_state.only_india = only_india_on
            st.rerun()

        if only_india_on:
            st.toast("Only India News is shown", icon="🇮🇳")

    # Search functionality
    with col4:
        search_query = st.text_input(
            "Search",
            placeholder="Search anything..."
        )

        if search_query:
            st.toast(f"Searching for: {search_query}", icon="🔍")
        
        # Update session state if search query changes
        if search_query != st.session_state.search_query:
            st.session_state.search_query = search_query
            st.session_state.current_page = 1  # Reset to first page
            st.session_state.news_data = None  # Force refresh of data

    st.write("\n\n")
    # Fetch and display news items
    with st.spinner("Fetching news items..."):
        news_data = fetch_news_data(
            st.session_state.search_query,
            st.session_state.current_page,
            only_india_on
        )
        news_items = news_data["data"]

    # Progress bar for visual feedback
    progress_bar = st.progress(0, text="Filtering news items...")
    progress_bar.empty()

    # Display news items
    for item in news_items:
        st.markdown(
            render_news_card(
                item["content"]["title"],
                item["content"]["summary"],
                item["created_at"],
                item["metadata"]["author"],
                item["source"]["url"],
                threat_info=item["threat_info"],
                tags=item["content"]["keywords"],
                item_id=str(item["id"]),
            ),
            unsafe_allow_html=True
        )

    # Pagination controls
    col_prev, col_spacer, col_next = st.columns([1, 10, 1])

    def handle_page_change():
        st.session_state.news_data = None  # Force refresh when page changes

    with col_prev:
        if st.button("← Prev", disabled=st.session_state.current_page == 1, key="prev_button"):
            st.session_state.current_page -= 1
            handle_page_change()
            st.rerun()

    with col_next:
        if st.button("Next →", key="next_button"):
            st.session_state.current_page += 1
            handle_page_change()
            st.rerun()

    # Custom CSS for pagination buttons
    st.markdown("""
    <style>
        div[data-testid="column"]:nth-of-type(1) button {
            width: 100%;
            margin-right: 0;
            box-sizing: border-box;
        }
        div[data-testid="column"]:nth-of-type(3) button {
            width: 100%;
            margin-left: 0;
            box-sizing: border-box;
        }
        div[data-testid="column"]:nth-of-type(2) {
            text-align: center;
        }
    </style>
    """, unsafe_allow_html=True)

# Analysis Column
with col2:
    # Trending Attack Words
    with st.container(border=True):
        data = {
            'trending_attack_words': [
                'Ransomware Attack', 'Phishing Attack', 'Data Leak', 'DDoS Attack', 
                'Credential Stuffing', 'Malware Infection', 'Zero-day Exploit', 
                'Insider Threat', 'SQL Injection', 'Advanced Persistent Threat (APT)'
            ],
            'percentage': [45, 30, 28, 25, 18, 15, 12, 10, 8, 5],
            'impact_rate': ['High', 'Medium', 'High', 'Medium', 'Low', 'High', 
                          'Critical', 'Medium', 'Low', 'Critical'],
            'detection_rate': [75, 80, 70, 65, 55, 85, 40, 50, 60, 35],
        }

        data_df = pd.DataFrame(data)

        st.subheader("Trending Attack Words")
        st.info(
            body="Here are the trending attack words and their impact rates.",
        )
        st.dataframe(
            data_df,
            column_order=("trending_attack_words", "percentage", "impact_rate"),
            hide_index=True,
            width=None,
            column_config={
                "trending_attack_words": st.column_config.TextColumn(
                    "Trending Attack Words",
                ),
                "percentage": st.column_config.ProgressColumn(
                    "Attack Percentage",
                    format="%f%%",
                    min_value=0,
                    max_value=100,
                ),
                "impact_rate": st.column_config.SelectboxColumn(
                    "Impact Rate",
                    options=["Low", "Medium", "High", "Critical"],
                ),
            }, 
            use_container_width=True
        )

    # Top Threat Sources
    with st.container(border=True):
        st.subheader("Top Threat Sources")

        # Pie chart data
        labels = ['Other Web Sources', 'Twitter', 'RSS Feed', 'Reddit RSS', 'Dark Web']
        values = [450, 300, 150, 100, 50]

        # Create pie chart
        fig = go.Figure(
            go.Pie(
                labels=labels,
                values=values,
                hole=0.3,
                marker=dict(
                    colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#c2c2f0'],
                    line=dict(color='#000000', width=2)
                ),
                hoverinfo="label+percent",
                textinfo="label+value",
                pull=[0.1, 0, 0, 0, 0],
            )
        )

        # Customize pie chart layout
        fig.update_layout(
            paper_bgcolor='#000000',
            plot_bgcolor='#000000',
            margin=dict(t=4, b=4, l=4, r=4),
            showlegend=True
        )

        # Display pie chart
        st.plotly_chart(fig, use_container_width=True)
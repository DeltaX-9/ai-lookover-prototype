import streamlit as st
st.set_page_config(
    page_title="Cyber Incident News Feed | Digital Fortress",
    page_icon="🏂",
    layout="wide",
    initial_sidebar_state="collapsed",
)
import pandas as pd
import json
from datetime import datetime
import time
from streamlit_theme import st_theme
from routes.component.news_card import render_news_card
from routes.component.header import render_header
import plotly.graph_objects as go
import numpy as np
from api.backend import news_feed_index_search_api
from routes.component.google_analytics import run_google_analytics

run_google_analytics()

current_theme_base = st_theme()
if current_theme_base:
    current_theme = current_theme_base["base"]
else:
    current_theme = "light"
    
st.session_state.current_theme = current_theme

render_header("News Feed")
st.title("Cyber Incident News Feed 📰")
st.write("\n\n")
## 2 Column Layout with one column for the news feed and the other for the analysis
col1, col2 = st.columns([2, 1])

ITEMS_PER_PAGE = 5
if 'current_page' not in st.session_state:
    st.session_state.current_page = 1
if 'search_query' not in st.session_state:
    st.session_state.search_query = ""
## News Feed
with col1:
    col3, col4 = st.columns([2, 1])
    with col3:
        st.subheader("News Feed")
        st.write("Stay updated with the latest cybersecurity news and incidents.")
        
    with col4:
        search_query = st.text_input("Search", placeholder="Search for news...")
        ## print(search_query)


        with st.spinner("Fetching news items..."):
            news_data = news_feed_index_search_api({
                "search_query": "*" if search_query == "" else search_query,
                "size": ITEMS_PER_PAGE,
                "skip": (st.session_state.current_page - 1) * ITEMS_PER_PAGE,
            })
            news_items = news_data["data"]


    # Display progress bar
    progress_bar = st.progress(0, text="Filtering news items...")

    # Filter news_items based on the search query with progress bar update
    filtered_news_items = []

    # for index, item in enumerate(news_items):
    #     # Simulate filtering delay (remove this in actual code)
    #     time.sleep(0.02)
    #     if matches_search(item, search_query):
    #         filtered_news_items.append(item)
    #     # Update progress bar
    #     progress_bar.progress((index + 1) / total_items, text="Filtering news items...")

    # Complete progress bar
    progress_bar.empty()

    # Pagination
    total_filtered_items = news_data["total_hits"]
    total_pages = (total_filtered_items + ITEMS_PER_PAGE - 1) // ITEMS_PER_PAGE



    # Calculate start and end index for pagination
    start_index = (st.session_state.current_page - 1) * ITEMS_PER_PAGE
    end_index = min(start_index, total_filtered_items)
    
    # Render news items for the current page
    for item in news_items:
        st.markdown(
            render_news_card(
                item["content"]["title"],
                item["content"]["summary"],
                item["created_at"],
                item["metadata"]["author"],
                item["source"]["url"],
                classification=item["threat_info"]["threat_type"],
                tags=item["content"]["keywords"],
                priority=(item["threat_info"]["severity"]).capitalize(),
                item_id=str(item["id"]),
            ),
            unsafe_allow_html=True
        )
    # Display pagination information
    st.write(f"Showing {start_index}-{start_index + ITEMS_PER_PAGE} of {total_filtered_items} news items.")

    # Pagination buttons
    col_prev, col_spacer, col_next = st.columns([1, 10, 1])

    with col_prev:
        if st.button("← Prev", disabled=st.session_state.current_page == 1, key="prev_button"):
            st.session_state.current_page -= 1
            st.rerun()

    with col_spacer:
        st.write(f"Page {st.session_state.current_page} of {total_pages}")

    with col_next:
        if st.button("Next →", disabled=st.session_state.current_page == total_pages, key="next_button"):
            st.session_state.current_page += 1
            st.rerun()

    # Custom CSS to adjust button width and alignment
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



## Analysis
with col2:
    # Define the data

    with st.container(border=True):

        data = {
            'trending_attack_words': [
                'Ransomware Attack', 'Phishing Attack', 'Data Leak', 'DDoS Attack', 'Credential Stuffing', 
                'Malware Infection', 'Zero-day Exploit', 'Insider Threat', 'SQL Injection', 'Advanced Persistent Threat (APT)'
            ],
            'percentage': [45, 30, 28, 25, 18, 15, 12, 10, 8, 5],
            'impact_rate': ['High', 'Medium', 'High', 'Medium', 'Low', 'High', 'Critical', 'Medium', 'Low', 'Critical'],
            'detection_rate': [75, 80, 70, 65, 55, 85, 40, 50, 60, 35],
        }

        data_df = pd.DataFrame(data)

        ## Title and description
        st.subheader("Trending Attack Words")
        st.info(
            body="Here are the trending attack words and their impact rates.",
            )
        st.dataframe(data_df,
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
                    }, use_container_width=True)
        

    with st.container(border=True):
        # Sample data
        st.subheader("Top Threat Sources")

        labels = ['Other Web Sources', 'Twitter', 'RSS Feed', 'Reddit RSS', 'Dark Web']
        values = [450, 300, 150, 100, 50]

        # Create a pie chart using Plotly
        fig = go.Figure(
            go.Pie(
                labels=labels,
                values=values,
                hole=0.3,  # This makes it look like a donut with depth
                marker=dict(
                    colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#c2c2f0'],  # Color gradient
                    line=dict(color='#000000', width=2)  # Adding a border to create a 3D-like effect
                ),
                hoverinfo="label+percent",  # Info on hover
                textinfo="label+value",  # Text on the pie chart
                pull=[0.1, 0, 0, 0, 0],  # Slightly pull one slice to create depth illusion
            )
        )

        # Customize layout for 3D-like effect and set background colors to black
        fig.update_layout(
            paper_bgcolor='#000000',  # Set paper background to black
            plot_bgcolor='#000000',   # Set plot background to black
            margin=dict(t=4, b=4, l=4, r=4),  # Remove all margins
            showlegend=True  # Optional: hide legend if not needed
        )

        # Display in Streamlit
        st.plotly_chart(fig, use_container_width=True)  # Make the chart fill the container width


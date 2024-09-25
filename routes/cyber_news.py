import streamlit as st
import pandas as pd
import json
from datetime import datetime
import time
from streamlit_theme import st_theme
from routes.component.news_card import render_news_card
news_items = json.loads(open("./data/buffer1.json").read())

st.set_page_config(
    page_title="Cyber Incident News Feed | Digital Fortress",
    page_icon="🏂",
    layout="wide",
    initial_sidebar_state="auto",
)


custom_css = """
<style>
/* Customize sidebar background color */
[data-testid="stSidebar"] {
    background-color: #0c0c0d   ;
    padding: 20px;
    # border-radius: 15px;
    border-right: 1px solid #fff;

}

/* Customize the font color and style */
[data-testid="stSidebar"] .css-1v3fvcr p {
    color: #4b0082;
    font-size: 18px;
    font-weight: bold;
}

/* Customize buttons inside the sidebar */
[data-testid="stSidebar"] button {
    background-color: #4b0082;
    color: white;
    border-radius: 10px;
}

/* Customize the slider inside the sidebar */
[data-testid="stSidebar"] .stSlider {
    background-color: #000;
}
</style>
"""

# Inject the CSS into the Streamlit app
st.markdown(custom_css, unsafe_allow_html=True)



current_theme_base = st_theme()
if current_theme_base:
    current_theme = current_theme_base["base"]
else:
    current_theme = "light"
    
st.session_state.current_theme = current_theme

print(current_theme)

st.title("Cyber Incident News Feed 📰")

## 2 Column Layout with one column for the news feed and the other for the analysis
col1, col2 = st.columns([2, 1])

ITEMS_PER_PAGE = 5

## News Feed
with col1:
    col3, col4 = st.columns([2, 1])
    with col3:
        st.subheader("News Feed")
        st.write("Stay updated with the latest cybersecurity news and incidents.")
        
    with col4:
        search_query = st.text_input("Search", placeholder="Search for news...")

    # Display progress bar
    progress_bar = st.progress(0, text="Filtering news items...")

    # Function to check if any field matches the search query
    def matches_search(item, query):
        fields_to_check = [
            item["content"]["title"],
            item["content"]["summary"],
            item["created_at"],
            item["metadata"]["author"],
            item["source"]["url"],
            item["threat_info"]["threat_type"],
            item["content"]["keywords"],
            item["threat_info"]["severity"]
        ]
        for field in fields_to_check:
            if isinstance(field, list):
                field = " ".join(field)
            if isinstance(field, str):
                if query.lower() in field.lower():
                    return True
                if query.lower() in field.lower().replace(" ", ""):
                    return True
                if query.lower() in field.lower().replace(" ", "-"):
                    return True
                if query.lower() in field.lower().replace(" ", "_"):
                    return True
                if query.lower() in field.lower().replace(" ", ""):
                    return True
                if query.lower() in field.lower().replace(" ", ""):
                    return True
                if query.lower() in field.lower().replace(" ", ""):
                    return True
        return False

    # Filter news_items based on the search query with progress bar update
    filtered_news_items = []
    total_items = len(news_items)
    for index, item in enumerate(news_items):
        # Simulate filtering delay (remove this in actual code)
        time.sleep(0.02)
        if matches_search(item, search_query):
            filtered_news_items.append(item)
        # Update progress bar
        progress_bar.progress((index + 1) / total_items, text="Filtering news items...")

    # Complete progress bar
    progress_bar.empty()

    # Pagination
    total_filtered_items = len(filtered_news_items)
    total_pages = (total_filtered_items + ITEMS_PER_PAGE - 1) // ITEMS_PER_PAGE

    # Use session state to store the current page
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 1

    # Calculate start and end index for pagination
    start_index = (st.session_state.current_page - 1) * ITEMS_PER_PAGE
    end_index = min(start_index + ITEMS_PER_PAGE, total_filtered_items)
    
    # Render news items for the current page
    for item in filtered_news_items[start_index:end_index]:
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
            ),
            unsafe_allow_html=True
        )

    # Display pagination information
    st.write(f"Showing {start_index + 1}-{end_index} of {total_filtered_items} news items.")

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

    # Chatbot input
    # user_input = st.text_input("Ask me anything...")
    # if user_input:
    #     st.write(f"You: {user_input}")

    #     # Chatbot output
    #     st.write("Chatbot: I'm still learning. I don't have an answer to that yet.")



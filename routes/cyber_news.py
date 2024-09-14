import streamlit as st
import pandas as pd
import json
from datetime import datetime

news_items = json.loads(open("buffer1.json").read())

st.set_page_config(
    page_title="Cyber Incident News Feed | Digital Fortress",
    page_icon="🏂",
    layout="wide",
    initial_sidebar_state="collapsed"
    )

def render_news_card(title, summary, date_string, source, link, classification="Unclassified", priority="Low", region="Global", tags=["Cybersecurity"]):
    # Define the format string
    format_string = "%a %b %d %H:%M:%S %z %Y"
    # Parse the date-time string
    parsed_date = datetime.strptime(date_string, format_string)

    timestamp = datetime.fromisoformat(str(parsed_date))

    # Format the timestamp
    formatted_timestamp = timestamp.strftime('%d %B %Y, %I:%M %p %Z')
    

    if tags is None:
        tags = []
    
    tag_html = "".join([f'<span style="background-color: #e0e0e0; color: #333; padding: 2px 6px; border-radius: 4px; font-size: 11px; margin-right: 5px;">{tag}</span>' for tag in tags])
    
    return f"""
    <div style="border: 1px solid #d0d0d0; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); overflow: hidden; margin-bottom: 24px; background-color: #ffffff; font-family: Arial, sans-serif;">
        <div style="border-bottom: 1px solid #e0e0e0; padding: 12px 16px; background-color: #f8f8f8; display: flex; justify-content: space-between; align-items: center;">
            <span style="font-weight: bold; color: #444; font-size: 13px;">Classification: {classification}</span>
            <span style="font-weight: bold; color: #444; font-size: 13px;">Priority: {priority}</span>
        </div>
        <div style="padding: 20px;">
            <h3 style="margin-top: 0; margin-bottom: 12px; font-size: 20px; line-height: 1.3; color: #1a1a1a;">
                <a href="{link}" target="_blank" style="text-decoration: none; color: inherit; font-weight: bold;">{title}</a>
            </h3>
            <p style="margin: 0 0 16px 0; color: #333; font-size: 15px; line-height: 1.6;">{summary}</p>
            <div style="display: flex; justify-content: space-between; align-items: center; font-size: 13px; color: #555; margin-bottom: 12px;">
                <span><strong>Posted at:</strong> {formatted_timestamp}</span>
                <span><strong>Source:</strong> {source}</span>
                <span><strong>Region:</strong> {region}</span>
            </div>
            <div style="margin-top: 12px;">
                {tag_html}
            </div>
        </div>
        <div style="background-color: #f0f0f0; padding: 12px 16px; text-align: right;">
            <a href="{link}" target="_blank" style="text-decoration: none; color: #0066cc; font-weight: bold; font-size: 14px;">Read Full Report →</a>
        </div>
    </div>
    """


st.title("Cyber Incident News Feed 📰")

## 2 Column Layout with one column for the news feed and the other for the analysis
col1, col2 = st.columns([2, 1])

## News Feed
with col1:
    col3, col4 = st.columns([2, 1])
    with col3:
        st.subheader("News Feed")
        st.write("Stay updated with the latest cybersecurity news and incidents.")
    with col4:
        st.text_input("Search", placeholder="Search for news...")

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
            ), 
            unsafe_allow_html=True
        )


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
    user_input = st.text_input("Ask me anything...")
    if user_input:
        st.write(f"You: {user_input}")

        # Chatbot output
        st.write("Chatbot: I'm still learning. I don't have an answer to that yet.")

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Cyber Incident News Feed | Digital Fortress",
    page_icon="🏂",
    layout="wide",
    initial_sidebar_state="collapsed")


st.title("Cyber Incident News Feed 📰")

## 2 Column Layout with one column for the news feed and the other for the analysis
col1, col2 = st.columns([2, 1])

## News Feed
with col1:
    st.header("News Feed")
    st.write("Here are the latest cyber incident news articles.")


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
    st.write("Here are the trending attack words and their impact rates.")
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

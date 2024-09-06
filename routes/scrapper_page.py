import streamlit as st
from pathlib import Path
from init import apify_client
# Set layout to wide
st.set_page_config(layout="wide")

def scrapper_page():
    # Title and description
    st.title("Scrapper Sources")
    st.write("This page allows you to enable the scrapper to scrape data from the web. After enabling the scrapper, you can customize the scrapper to scrape data from a specific website.")

    # Create columns
    columns = st.columns(2)

    with columns[0]:
        st.header("Sources")
        sources = ["Twitter (X)", "Reddit", "Hacker News", "Google News"]
        source = st.selectbox("Select Source", sources)
        st.write(f"You selected: {source}")
    
    with columns[1]:
        if source == "Twitter (X)":
            st.header("Schedule Scrapper")
            st.write("You can schedule the scrapper to scrape data from Twitter.")
            st.write("You can customize the scrapper to scrape data from a specific website.")
            
            st.header("Customize Scrapper")
            st.write("Customize the scrapper parameters:")
            
            search_terms = st.text_area("Search Term")
            include_search_terms = st.checkbox("Include Search Terms")
            max_items = st.number_input("Max Items", value=1000)
            minimum_favorites = st.number_input("Minimum Favorites", value=5)
            minimum_replies = st.number_input("Minimum Replies", value=5)
            minimum_retweets = st.number_input("Minimum Retweets", value=5)
            only_image = st.checkbox("Only Image")
            only_quote = st.checkbox("Only Quote")
            only_twitter_blue = st.checkbox("Only Twitter Blue")
            only_verified_users = st.checkbox("Only Verified Users")
            only_video = st.checkbox("Only Video")
            custom_map_function = st.text_area("Custom Map Function", value="(object) => { return {...object} }")


            
            
        



            sort = st.selectbox("Sort", ["Latest", "Popular"])
            tweet_language = st.selectbox("Tweet Language", ["en", "es", "fr", "de", "ja", "ko", "pt", "ru", "ar", "hi", "tr"])

            if st.button("Scrap Data"):
                st.write("Scrapper scheduled successfully!")


scrapper_page()
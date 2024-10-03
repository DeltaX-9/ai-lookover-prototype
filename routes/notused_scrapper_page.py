from init.mongodb_scrapped import get_mongo_client
import streamlit as st
from pathlib import Path
from init.apify_client import apify_client
from init.typesense_client import typesense_client


client, db = get_mongo_client()

# data_jobstatuses = collection_jobstatuses.find({}).sort("updated_at", -1).limit(10)
# for jobstatus in data_jobstatuses:
#     ## print(jobstatus)
# Set layout to wide
st.set_page_config(layout="wide")

def scrapper_page():
    # Title and description
    st.title("Scrapper Sources")
    st.write("This page allows you to enable the scrapper to scrape data from the web. After enabling the scrapper, you can customize the scrapper to scrape data from a specific website.")

    # Create columns
    columns = st.columns(2)

    with columns[0]:
        sources = ["Twitter (X)", "Reddit", "Hacker News", "Google News"]
        source = st.selectbox("Select Source", sources)
        st.write(f"You selected: {source}")

        with st.expander("Scrapper Schedule"):
            st.header("Schedule Scrapper")
            st.write("You can schedule the scrapper to scrape data from Twitter.")
            st.write("You can customize the scrapper to scrape data from a specific website.")
            # Input boxes for each cron field
            minute = st.text_input("Minute (0-59 or *):", value="*")
            hour = st.text_input("Hour (0-23 or *):", value="*")
            day_of_month = st.text_input("Day of Month (1-31 or *):", value="*")
            month = st.text_input("Month (1-12 or *):", value="*")
            day_of_week = st.text_input("Day of Week (0-6 or * where 0=Sunday):", value="*")

            # Displaying the complete cron expression
            cron_expression = f"{minute} {hour} {day_of_month} {month} {day_of_week}"

            st.write("Your cron expression is:")
            st.code(cron_expression)

        if source == "Twitter (X)":
            
            with st.expander("Scrapper Configuration"):
                st.header("Customize Scrapper")
                st.write("Customize the scrapper parameters:")
                

                search_terms = st.text_area("Search Term")
                include_search_terms = st.checkbox("Include Search Terms")

                author_name = st.text_input("Author Name")
                max_items = st.number_input("Max Items")
                minimum_favorites = st.number_input("Minimum Favorites")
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

        with st.expander("Confirm Runner"):
            if st.button("Confirm Runner"):
                st.write("Runner confirmed successfully!")
    
    with columns[1]:
        with st.expander("Runners", expanded=True):
            tab1 , tab2 = st.tabs(["Active Runners", "Previous Runs"])
            with tab1:
                st.write("Active Runners")
            with tab2:
                collection_jobstatuses = db['jobstatuses']
                data_jobstatuses = list(collection_jobstatuses.find({}).sort("updated_at", -1).limit(10))

                for jobstatus in data_jobstatuses:
                    with st.container(border=True):
                        st.write(f"Job ID: {jobstatus['_id']}")
                        st.write(f"Status: {jobstatus['status']}")
            
            


scrapper_page()
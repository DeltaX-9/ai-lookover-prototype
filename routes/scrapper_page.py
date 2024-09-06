import streamlit as st
from pathlib import Path
from init.apify_client import apify_client
from init.typesense_client import typesense_client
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

            if st.button("Scrap Data"):
                st.write("Scrapper scheduled successfully!")

                actor_call = apify_client.actor('apidojo/tweet-scraper').call(
                    run_input={
                        "customMapFunction": "(object) => { return {...object} }",
                        "includeSearchTerms": False,
                        "maxItems": max_items,
                        "minimumFavorites": minimum_favorites,
                        "minimumReplies": minimum_replies,
                        "minimumRetweets": minimum_retweets,
                        "onlyImage": False,
                        "onlyQuote": False,
                        "onlyTwitterBlue": False,
                        "onlyVerifiedUsers": False,
                        "onlyVideo": False,
                        # "searchTerms": len(search_terms search_terms.split(","),
                        "sort": "Latest",
                        "tweetLanguage": "en",
                        "author": author_name
                    }
                )

                # Fetch results from the Actor run's default dataset
                dataset_items = apify_client.dataset(actor_call['defaultDatasetId']).list_items().items

                # Import dataset items to Typesense collection
                typesense_client.collections['com-x-post'].documents.import_(dataset_items)
                


scrapper_page()
import streamlit as st
from init.apify_client import apify_client
import json
import os


script_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(script_dir, "../configs/apify_screenshot_scrapper.json")
apify_web_scraper_config = json.load(open(config_path))

def scrape(url):
    apify_web_scraper_config.update({"urls": [{
        "url": url,
    }]})

    # Start an Actor and wait for it to finish
    actor_call = apify_client.actor('apify/screenshot-url').call(
        run_input=apify_web_scraper_config
    )

    # Fetch results from the Actor run's default dataset
    dataset_items = apify_client.dataset(actor_call['defaultDatasetId']).list_items().items

    ## Save it in JSON file
    # with open('data.json', 'w') as f:
    #     json.dump(dataset_items, f)

    return dataset_items



def screenshot_scrapper():
    st.title("Screenshot Scrapper")

    st.write("This tool allows you to scrape screenshots from a website.")

    url = st.text_input("Enter the URL of the website you want to scrape screenshots from:")



    if st.button("Scrape screenshots"):
        scrapped_data = scrape(url)
        image_url = scrapped_data[0]["screenshotUrl"]
        st.write("Here is the screenshot of the website:")
        st.image(image_url, use_column_width=True)


screenshot_scrapper()
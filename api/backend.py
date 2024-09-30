import os
import requests

BASE_URL = os.getenv('BACKEND_API_URL')
def search_api(event):
    response = requests.post(
        f'{BASE_URL}/search/ai',
        data=event
    )

    return response.json()


def get_rss_feed(event):
    response = requests.get(
        f'{BASE_URL}/rss-feed?source=hacker-news'
    )

    return response.json()


def  get_twitter_data(event):
    return requests.get(
        f'{BASE_URL}/scrapper/twitter?query={event["query"]},ransomware&max_item={event["max_item"]}'
    ).json()


def get_stats_analysis_overview():
    response = requests.get(
        f'{BASE_URL}/stats/66f8157ff5dd40bb579fbc65'
    )

    return response.json()


def news_feed_index_search_api(event):
    response = requests.post(
        f'{BASE_URL}/search/index',
        data=event
    )

    return response.json()


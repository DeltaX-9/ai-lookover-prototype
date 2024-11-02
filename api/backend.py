import os
import requests
import json
from api.serach_query import search_query, india_only_search_query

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


def query_api(event):
    print(event)
    response = requests.post(
        f'{BASE_URL}/search/index/v2',
        data=json.dumps(event, indent=2),
        headers={
            'Content-Type': 'application/json'
        }
    )

    return response.json()

def news_feed_index_search_api(event, only_india= False):
    #print("Hitting news_feed_index_search_api")
    # data = json.loads(open('./data/sample_index.json').read())
    data = search_query(event) if not only_india else india_only_search_query(event)
    data["type"] = "query"

    # print("Data: ", json.dumps(data, indent=2))

    #print("Data: ", json.dumps(data, indent=2))
    response = requests.post(
        f'{BASE_URL}/search/index/v2',
        data=json.dumps(data, indent=2),
        headers={
            'Content-Type': 'application/json'
        }
    )
    return response.json()



def get_last_scrap_time():
    response = requests.get(
        f'{BASE_URL}/stats/last-scrap-time'
    )

    return response.json()
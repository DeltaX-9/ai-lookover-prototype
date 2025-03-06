import os
import requests
import json
from api.serach_query import search_query, india_only_search_query, search_query_v2, get_document_by_id

BASE_URL = os.getenv('BACKEND_API_URL')
def search_api(event):
    response = requests.post(
        f'{BASE_URL}/search/ai',
        json=event
    )

    return response.json()

def get_ioc_data(ioc_type, ioc_value):
    # response = requests.get(
    #     f'{BASE_URL}/search/ioc/{ioc_type}/{ioc_value}'
    # )

    # return response.json()

    with open("./data/ioc_md5_sample.json", "r") as f:
        return json.load(f)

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

def news_feed_index_search_api(event, only_india=False):
    
    print(event)
    headers = {
        'Content-Type': 'application/json',
        'Accept-Encoding': 'gzip, deflate',  # Explicitly handle compression
    }

    response = requests.post(
        f'{BASE_URL}/search/index/v3',
        json=search_query_v2(event),  # Use json parameter instead of data
        headers=headers
    )

    try:
        return response.json()
    except Exception as e:
        print(f"Error decoding response:  {str(e)}")
        print(f"Response status code: {response.status_code}")
        print(f"Response headers: {response.headers}")
        return None


def get_last_scrap_time():
    response = requests.get(
        f'{BASE_URL}/stats/last-scrap-time'
    )

    return response.json()


def get_news_detail(doc_id):
    headers = {
        'Content-Type': 'application/json',
        'Accept-Encoding': 'gzip, deflate',  # Explicitly handle compression
    }

    response = requests.post(
        f'{BASE_URL}/search/index/v3',
        json=get_document_by_id(doc_id),  # Use json parameter instead of data
        headers=headers
    )

    try:
        return response.json()
    except Exception as e:
        print(f"Error decoding response:  {str(e)}")
        print(f"Response status code: {response.status_code}")
        print(f"Response headers: {response.headers}")
        return None
    

def get_apt_details():
    with open("./data/processed_data_viceroy_tiger.json", "r") as f:
        return json.load(f)
    

def get_apt_group():
    file_data = json.load(open("./data/apt_group.json", "r"))
    return file_data

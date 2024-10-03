import xmltodict
import json
import requests


def get_hacker_news_feed():
    url = "https://feeds.feedburner.com/TheHackersNews?format=xml"
    response = requests.get(url)

    ## Convert xml to json
    data_dict = xmltodict.parse(response.text)
    data_json = json.dumps(data_dict)
    data = json.loads(data_json)
    return data["rss"]["channel"]["item"]


def garham_cluley():
    url = "https://grahamcluley.com/feed/"
    response = requests.get(url)
    ## print(response.text)
    ## Convert xml to json
    data_dict = xmltodict.parse(response.text)
    data_json = json.dumps(data_dict)
    data = json.loads(data_json)
    ## print(data)
    ## print(data["rss"]["channel"]["item"])
from googleapiclient.discovery import build

my_api_key = "AIzaSyDH5uT_aKPLuqDjwBq-LzO377gyiD090VE" #The API_KEY you acquired
my_cse_id = "a1a606c0aa8a546da" #The search-engine-ID you created


def google_search(search_term, api_key, cse_id, **kwargs):
    service = build("customsearch", "v1", developerKey=api_key)
    res = service.cse().list(q=search_term, cx=cse_id, **kwargs).execute()
    return res['items']


results = google_search('meta llama 3', my_api_key, my_cse_id, num=5)
for result in results:
    print(result['link'])
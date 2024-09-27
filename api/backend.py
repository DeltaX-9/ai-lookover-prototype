import os
import requests

BASE_URL = os.getenv('BACKEND_API_URL')
def search_api(event):
    response = requests.post(
        f'{BASE_URL}/search',
        data=event
    )

    return response.json()
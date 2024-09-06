from dotenv import load_dotenv
load_dotenv()
from apify_client import ApifyClient
import os
apify_client = ApifyClient(token=os.environ['APIFY_TOKEN'])
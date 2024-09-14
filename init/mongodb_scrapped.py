from pymongo import MongoClient
import os


mongodb_uri_scrapped_db = os.getenv('MONGODB_URI_SCRAPPED_DB')

# Initialize the MongoDB client
def get_mongo_client():    
    client = MongoClient(mongodb_uri_scrapped_db)
    
    # Optionally, you can specify the database name if you want
    db = client['test-scrapped']
    
    return client, db

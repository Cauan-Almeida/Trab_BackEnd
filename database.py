from pymongo import MongoClient

MONGO_URL = "mongodb://mongodb:27017"

client = MongoClient(MONGO_URL)

db = client["biblioteca"]

books_collection = db["books"]
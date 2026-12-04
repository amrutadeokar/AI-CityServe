import os
import certifi
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

client = MongoClient(
    MONGO_URI,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=10000
)

db = client["ai_cityserve"]

users_collection = db["users"]
complaints_collection = db["complaints"]
requests_collection = db["service_requests"]
feedback_collection = db["feedback"]

from gridfs import GridFS

images_fs = GridFS(db, collection="complaint_images")

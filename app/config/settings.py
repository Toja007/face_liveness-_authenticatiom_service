from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME = os.getenv("APP_NAME")

VERSION = os.getenv("VERSION")

HOST = os.getenv("HOST")

PORT = int(os.getenv("PORT"))
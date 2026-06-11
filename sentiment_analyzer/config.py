import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")
TIMEOUT = int(os.getenv("TIMEOUT", "30"))

if not API_KEY:
    raise ValueError("请在 .env 文件中设置 API_KEY")
if not BASE_URL:
    raise ValueError("请在 .env 文件中设置 BASE_URL")
if not MODEL_NAME:
    raise ValueError("请在 .env 文件中设置 MODEL_NAME")
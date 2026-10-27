import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "http://localhost:8080/api/v1")
print(f"BASE_URL = {BASE_URL}")

# with psycopg.connect(
#         "postgresql://postgres:123456@localhost:5432/my-shows-rating",
#         row_factory=dict_row) as conn:

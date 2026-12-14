import os
from dotenv import load_dotenv

load_dotenv()

print("USERNAME set:", os.getenv("USERNAME") is not None)
print("PASSWORD set:", os.getenv("PASSWORD") is not None)
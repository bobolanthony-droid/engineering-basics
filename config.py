import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("FAKE_API_KEY")

def get_api_key():
    key = os.getenv("FAKE_API_KEY")
    if key is None :
        raise ValueError("No API key existing")
    return key

if __name__ == "__main__":
    key = get_api_key()
    print("Key loaded:", key[:7])
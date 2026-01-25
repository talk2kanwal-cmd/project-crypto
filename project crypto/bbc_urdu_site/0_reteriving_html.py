import requests
import time 
from fake_useragent import UserAgent

url="https://www.bbc.com/urdu/topics/cjgn7n9zzq7t"
session = requests.Session()

# Create a UserAgent instance
ua = UserAgent()

# Set headers with a random fake user agent
headers = {'User-Agent': ua.random}

r = session.get(url, headers=headers)
#print(r.text)
with open("file.html", "w", encoding="utf-8") as f:
    f.write(r.text)

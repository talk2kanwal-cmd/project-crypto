# Simple test
import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/urdu"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

# Just see what's on the page
print("Page title:", soup.title.text if soup.title else "No title")
print("\nAll h2 tags:")
for h2 in soup.find_all('h2')[:5]:
    print("-", h2.text.strip())

print("\nAll h3 tags:")
for h3 in soup.find_all('h3')[:5]:
    print("-", h3.text.strip())
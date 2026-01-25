import requests
from bs4 import BeautifulSoup

url = 'https://www.bbc.com/urdu'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

# Find the news items
news_items = soup.find_all('div', class_='bbc-bjn8wh')

print(f'Found {len(news_items)} news items')

for i, item in enumerate(news_items[:5]):  # Check first 5
    print(f'\nItem {i+1}:')
    h3 = item.find('h3')
    if h3:
        print(f'  H3 text: {h3.get_text().strip()[:50]}')
        # Check if h3 has href
        if h3.name == 'a' or h3.find('a'):
            link_tag = h3 if h3.name == 'a' else h3.find('a')
            print(f'  Link from h3: {link_tag.get("href")}')
        else:
            print('  No link in h3')

    a_tag = item.find('a')
    if a_tag:
        print(f'  A tag href: {a_tag.get("href")}')
        print(f'  A tag text: {a_tag.get_text().strip()[:50]}')
    else:
        print('  No a tag found in item')

    # Check if there's a link in child elements
    all_a = item.find_all('a')
    if all_a:
        print(f'  All a tags in item: {len(all_a)}')
        for j, a in enumerate(all_a):
            print(f'    A {j+1}: {a.get("href")} - {a.get_text().strip()[:30]}')

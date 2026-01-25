import requests
from bs4 import BeautifulSoup

url = 'https://www.bbc.com/urdu'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

# Look for all divs with class containing 'promo'
all_divs = soup.find_all('div')
promo_related = [div for div in all_divs if 'promo' in str(div.get('class', []))]
print(f'Found {len(promo_related)} divs with promo in class')

# Look for all divs with class containing 'media'
media_related = [div for div in all_divs if 'media' in str(div.get('class', []))]
print(f'Found {len(media_related)} divs with media in class')

# Look for article tags
articles = soup.find_all('article')
print(f'Found {len(articles)} article tags')

# Look for section tags
sections = soup.find_all('section')
print(f'Found {len(sections)} section tags')

# Look for li tags
li_tags = soup.find_all('li')
print(f'Found {len(li_tags)} li tags')

# Print some classes from divs
if promo_related:
    print('Promo div classes:', promo_related[0].get('class'))
if media_related:
    print('Media div classes:', media_related[0].get('class'))

# Check the first few h3 tags and their parents
h3_tags = soup.find_all('h3')
for i, h3 in enumerate(h3_tags[:3]):
    parent = h3.parent
    print(f'H3 {i+1} parent tag: {parent.name}, class: {parent.get("class")}')
    grandparent = parent.parent if parent else None
    if grandparent:
        print(f'H3 {i+1} grandparent tag: {grandparent.name}, class: {grandparent.get("class")}')

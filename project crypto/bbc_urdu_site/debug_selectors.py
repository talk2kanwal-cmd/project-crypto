import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/urdu"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

print("Page title:", soup.title.text if soup.title else "No title")

# Check for the class we were using
bbc_bjn8wh = soup.find_all('div', class_='bbc-bjn8wh')
print(f"\nFound {len(bbc_bjn8wh)} divs with class 'bbc-bjn8wh'")

# Check for other possible classes
all_divs = soup.find_all('div')
classes = set()
for div in all_divs:
    if div.get('class'):
        for cls in div.get('class'):
            if 'bbc-' in cls:
                classes.add(cls)

print(f"\nFound {len(classes)} unique bbc- classes:")
for cls in sorted(list(classes))[:10]:  # Show first 10
    print(f"  {cls}")

# Check for article tags
articles = soup.find_all('article')
print(f"\nFound {len(articles)} article tags")

# Check for h3 tags and their parents
h3_tags = soup.find_all('h3')
print(f"\nFound {len(h3_tags)} h3 tags")

for i, h3 in enumerate(h3_tags[:3]):
    parent = h3.parent
    print(f"\nH3 {i+1}: {h3.get_text().strip()[:50]}...")
    print(f"  Parent: {parent.name}, class: {parent.get('class')}")
    grandparent = parent.parent if parent else None
    if grandparent:
        print(f"  Grandparent: {grandparent.name}, class: {grandparent.get('class')}")

# Check for sections
sections = soup.find_all('section')
print(f"\nFound {len(sections)} section tags")

for i, section in enumerate(sections[:3]):
    print(f"\nSection {i+1}: class: {section.get('class')}")
    h3_in_section = section.find_all('h3')
    print(f"  H3 tags in section: {len(h3_in_section)}")
    if h3_in_section:
        print(f"  First H3: {h3_in_section[0].get_text().strip()[:50]}...")

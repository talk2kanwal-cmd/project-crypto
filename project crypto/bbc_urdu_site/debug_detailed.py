import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/urdu"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

# Find article elements - updated selector based on site structure
news_items = soup.find_all('div', class_='bbc-bjn8wh')

print(f"Found {len(news_items)} news items")

for i, item in enumerate(news_items[:3]):  # Check first 3
    print(f"\n--- Item {i+1} ---")
    print(f"Item classes: {item.get('class')}")

    # Find the h3 element which contains the title
    title_elem = item.find('h3')
    print(f"H3 found: {title_elem is not None}")
    if title_elem:
        print(f"H3 text: {title_elem.get_text().strip()[:50]}...")
        print(f"H3 tag name: {title_elem.name}")

    # The link is usually in the h3 itself or a nearby a tag
    if title_elem:
        link_elem = title_elem.find('a') if title_elem.name != 'a' else title_elem
        print(f"Link from h3: {link_elem is not None}")
        if link_elem:
            print(f"Link href: {link_elem.get('href', '')}")

    # Also check for any a tag in the item
    any_a = item.find('a')
    print(f"Any A tag in item: {any_a is not None}")
    if any_a:
        print(f"A tag href: {any_a.get('href', '')}")
        print(f"A tag text: {any_a.get_text().strip()[:50]}...")

    # Check the condition
    has_title = title_elem is not None
    has_link = (link_elem if 'link_elem' in locals() else None) is not None or any_a is not None
    print(f"Would add article: {has_title and has_link}")

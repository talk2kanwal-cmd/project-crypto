import sys
sys.stdout.reconfigure(encoding='utf-8')

import requests
from bs4 import BeautifulSoup
import pandas as pd
import re
from collections import Counter
import matplotlib.pyplot as plt
import seaborn as sns

# For NLP tasks
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import PorterStemmer, LancasterStemmer
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from textblob import TextBlob
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

# Download required NLTK data
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')

def scrape_bbc_urdu():
    """Scrape news from BBC Urdu homepage"""
    url = "https://www.bbc.com/urdu"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        articles = []

        # Find article elements - updated selector based on site structure
        news_items = soup.find_all('div', class_='bbc-bjn8wh')

        for item in news_items:
            try:
                # Find the h3 element which contains the title
                title_elem = item.find('h3')
                if not title_elem:
                    continue

                # The link is usually in the h3 itself or a nearby a tag
                link_elem = title_elem.find('a') if title_elem.name != 'a' else title_elem
                if not link_elem:
                    link_elem = item.find('a')

                if title_elem and link_elem:
                    title = title_elem.get_text().strip()
                    link = link_elem.get('href', '')

                    # Make absolute URL
                    if link and not link.startswith('http'):
                        link = 'https://www.bbc.com' + link

                    articles.append({
                        'title': title,
                        'link': link,
                        'text': title  # Using title as main text for analysis
                    })
            except Exception as e:
                continue

        return articles

    except Exception as e:
        print(f"Error scraping website: {e}")
        return []

# Scrape the data
print("Step 1: Scraping data...")
articles = scrape_bbc_urdu()
print(f"Scraped {len(articles)} articles")

if len(articles) == 0:
    print("No articles found. Please check the CSS selectors.")
else:
    # Print first few articles to verify
    print("\nFirst few articles:")
    for i, article in enumerate(articles[:3]):
        print(f"{i+1}. {article['title'][:50]}... - {article['link']}")

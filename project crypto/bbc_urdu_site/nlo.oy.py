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
        
        # Find article elements - you might need to adjust these selectors
        news_items = soup.find_all('div', class_=['media__content', 'promo__content']) 
        
        for item in news_items:
            try:
                title_elem = item.find('h3') or item.find('a')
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

# step 1
# Scrape the data
articles = scrape_bbc_urdu()
print(f"Scraped {len(articles)} articles")


#Step 2: Text Preprocessing and Normalization
def normalize_text(text):
    """Normalize Urdu/Arabic text"""
    if not isinstance(text, str):
        return ""
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Remove numbers and English characters (keep only Urdu/Arabic and basic punctuation)
    text = re.sub(r'[a-zA-Z0-9]', '', text)
    
    # Normalize Arabic/Urdu characters (optional - for specific character normalization)
    # This can be expanded based on specific needs
    
    return text.strip()

def clean_text(text):
    """Basic text cleaning"""
    # Remove URLs
    text = re.sub(r'http\S+', '', text)
    # Remove special characters but keep basic Urdu/Arabic punctuation
    text = re.sub(r'[^\w\s\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]', ' ', text)
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

# Apply cleaning and normalization
for article in articles:
    article['cleaned_text'] = clean_text(article['title'])
    article['normalized_text'] = normalize_text(article['cleaned_text'])
    
#Step 3: Tokenization
def urdu_tokenizer(text):
    """Simple tokenizer for Urdu text"""
    # Split on whitespace and basic punctuation
    tokens = re.findall(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]+', text)
    return tokens

# Tokenize the text
for article in articles:
    article['tokens'] = urdu_tokenizer(article['normalized_text'])
    
#Step 4: Stemming and Lemmatization
class BasicUrduStemmer:
    """Basic stemmer for Urdu words"""
    
    def __init__(self):
        # Common Urdu suffixes (you can expand this list)
        self.suffixes = [
            'وں', 'یں', 'وں', 'یں', 'ے', 'ی', 'و', 'ا', 'ئ', 'ہ'
        ]
    
    def stem(self, word):
        """Remove common suffixes"""
        for suffix in self.suffixes:
            if word.endswith(suffix) and len(word) > len(suffix) + 1:
                word = word[:-len(suffix)]
                break
        return word

# Initialize stemmer and lemmatizer
urdu_stemmer = BasicUrduStemmer()

# For English text (if any), use NLTK stemmers
english_stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

def process_tokens(tokens):
    """Apply stemming and determine if lemmatization is needed"""
    stemmed_tokens = []
    
    for token in tokens:
        # Check if token contains Urdu characters
        if re.search(r'[\u0600-\u06FF]', token):
            stemmed_tokens.append(urdu_stemmer.stem(token))
        else:
            # For English tokens (if any)
            stemmed_tokens.append(english_stemmer.stem(token))
    
    return stemmed_tokens

# Apply stemming
for article in articles:
    article['stemmed_tokens'] = process_tokens(article['tokens'])
#step 5
#Step 5: Sentiment Analysis
class UrduSentimentAnalyzer:
    """Basic sentiment analyzer for Urdu text"""
    
    def __init__(self):
        # Basic Urdu sentiment lexicon (you should expand this significantly)
        self.positive_words = {
            'اچھا', 'خوش', 'عمدہ', 'زبردست', 'بہترین', 'کمال', 'شاندار', 
            'پیار', 'مسرت', 'خوشی', 'مبارک', 'کامیاب'
        }
        
        self.negative_words = {
            'برا', 'خراب', 'ناکام', 'مایوس', 'غم', 'تکلیف', 'پریشانی',
            'نفرت', 'غصہ', 'برائی', 'مشکل', 'مصیبت'
        }
    
    def analyze_sentiment(self, text):
        """Analyze sentiment of Urdu text"""
        tokens = urdu_tokenizer(text.lower())
        
        positive_count = sum(1 for token in tokens if token in self.positive_words)
        negative_count = sum(1 for token in tokens if token in self.negative_words)
        
        if positive_count > negative_count:
            return 'positive', positive_count / (positive_count + negative_count + 1)
        elif negative_count > positive_count:
            return 'negative', negative_count / (positive_count + negative_count + 1)
        else:
            return 'neutral', 0.5

# Initialize sentiment analyzer
sentiment_analyzer = UrduSentimentAnalyzer()

# Perform sentiment analysis
for article in articles:
    sentiment, score = sentiment_analyzer.analyze_sentiment(article['normalized_text'])
    article['sentiment'] = sentiment
    article['sentiment_score'] = score
#Step 6: Complete Analysis Pipeline
def complete_analysis_pipeline():
    """Complete pipeline from scraping to analysis"""
    
    # Step 1: Scrape data
    print("Step 1: Scraping data...")
    articles = scrape_bbc_urdu()
    
    if not articles:
        print("No articles found. Please check the CSS selectors.")
        return None
    
    # Step 2: Preprocessing
    print("Step 2: Preprocessing text...")
    for article in articles:
        article['cleaned_text'] = clean_text(article['title'])
        article['normalized_text'] = normalize_text(article['cleaned_text'])
    
    # Step 3: Tokenization
    print("Step 3: Tokenizing text...")
    for article in articles:
        article['tokens'] = urdu_tokenizer(article['normalized_text'])
    
    # Step 4: Stemming
    print("Step 4: Applying stemming...")
    for article in articles:
        article['stemmed_tokens'] = process_tokens(article['tokens'])
    
    # Step 5: Sentiment Analysis
    print("Step 5: Performing sentiment analysis...")
    for article in articles:
        sentiment, score = sentiment_analyzer.analyze_sentiment(article['normalized_text'])
        article['sentiment'] = sentiment
        article['sentiment_score'] = score
    
    return articles

# Run complete pipeline
results = complete_analysis_pipeline()
#Step 7: Visualization and Results
def visualize_results(articles):
    """Create visualizations of the analysis results"""
    
    # Convert to DataFrame for easier analysis
    df = pd.DataFrame(articles)
    
    print("\n=== ANALYSIS RESULTS ===")
    print(f"Total articles analyzed: {len(df)}")
    print(f"Sentiment distribution:")
    print(df['sentiment'].value_counts())
    
    # Sentiment distribution pie chart
    plt.figure(figsize=(15, 5))
    
    plt.subplot(1, 3, 1)
    sentiment_counts = df['sentiment'].value_counts()
    plt.pie(sentiment_counts.values, labels=sentiment_counts.index, autopct='%1.1f%%')
    plt.title('Sentiment Distribution')
    
    # Most common words
    plt.subplot(1, 3, 2)
    all_tokens = [token for tokens in df['tokens'] for token in tokens]
    word_freq = Counter(all_tokens)
    common_words = word_freq.most_common(10)
    
    words, counts = zip(*common_words)
    plt.bar(range(len(words)), counts)
    plt.xticks(range(len(words)), words, rotation=45)
    plt.title('Top 10 Most Frequent Words')
    
    # Sentiment scores distribution
    plt.subplot(1, 3, 3)
    plt.hist(df['sentiment_score'], bins=20, alpha=0.7)
    plt.title('Sentiment Scores Distribution')
    plt.xlabel('Sentiment Score')
    plt.ylabel('Frequency')
    
    plt.tight_layout()
    plt.show()
    
    # Display sample results
    print("\n=== SAMPLE ARTICLES WITH SENTIMENT ===")
    for i, article in enumerate(articles[:5]):
        print(f"\nArticle {i+1}:")
        print(f"Title: {article['title']}")
        print(f"Sentiment: {article['sentiment']} (Score: {article['sentiment_score']:.2f})")
        print(f"Tokens: {article['tokens'][:5]}...")  # Show first 5 tokens

# Visualize results
if results:
    visualize_results(results)
    
    # Save results to CSV
    df = pd.DataFrame(results)
    df.to_csv('bbc_urdu_analysis.csv', index=False, encoding='utf-8')
    print("\nResults saved to 'bbc_urdu_analysis.csv'")
#Step 8: Advanced Features (Optional)
def advanced_analysis(articles):
    """Advanced text analysis features"""
    
    # TF-IDF Analysis
    texts = [article['normalized_text'] for article in articles]
    
    # Create a simple vectorizer (for demonstration)
    vectorizer = CountVectorizer(
        tokenizer=urdu_tokenizer,
        max_features=100
    )
    
    try:
        X = vectorizer.fit_transform(texts)
        feature_names = vectorizer.get_feature_names_out()
        
        print("\n=== TF-IDF TOP FEATURES ===")
        # Sum across documents to get overall importance
        word_importances = X.sum(axis=0)
        important_words = sorted(
            zip(feature_names, word_importances.A1),
            key=lambda x: x[1],
            reverse=True
        )[:10]
        
        for word, importance in important_words:
            print(f"{word}: {importance}")
            
    except Exception as e:
        print(f"TF-IDF analysis skipped: {e}")

# Run advanced analysis
if results:
    advanced_analysis(results)
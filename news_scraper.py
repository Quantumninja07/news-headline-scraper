"""News Headline Scraper
A simple web scraper that fetches current news headlines from a popular news website.
Uses requests and BeautifulSoup libraries.
"""

import requests
from bs4 import BeautifulSoup
import sys

def fetch_news_headlines(url):
    """
    Fetches and extracts news headlines from a given URL.
    
    Args:
        url (str): The URL of the news website to scrape
    
    Returns:
        list: A list of headline strings
    """
    try:
        # Send HTTP GET request to the URL
        print(f"Fetching news from: {url}")
        response = requests.get(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        response.raise_for_status()
        
        # Parse the HTML content with BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract headlines - adjust selectors based on target website
        # Common patterns: h1, h2, h3 tags or specific classes
        headlines = []
        
        # Try multiple common headline selectors
        headline_tags = soup.find_all(['h1', 'h2', 'h3'], class_=lambda x: x and any(
            keyword in str(x).lower() for keyword in ['headline', 'title', 'story', 'article']
        ))
        
        # Fallback to all h1, h2 tags if specific classes not found
        if not headline_tags:
            headline_tags = soup.find_all(['h1', 'h2'], limit=20)
        
        # Extract and clean headline text
        for tag in headline_tags:
            text = tag.get_text(strip=True)
            if text and len(text) > 10:  # Filter out very short text
                headlines.append(text)
        
        return headlines
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return []
    except Exception as e:
        print(f"Error parsing content: {e}")
        return []

def main():
    """
    Main function to run the news scraper.
    """
    # Example news website URLs (change to your preferred news source)
    # Note: Always respect robots.txt and terms of service
    news_urls = [
        'https://news.ycombinator.com/',  # Hacker News
        'https://www.reddit.com/r/news/',  # Reddit News
    ]
    
    # Use first URL or get from command line argument
    url = news_urls[0]
    if len(sys.argv) > 1:
        url = sys.argv[1]
    
    print("=" * 60)
    print("NEWS HEADLINE SCRAPER")
    print("=" * 60)
    print()
    
    # Fetch and display headlines
    headlines = fetch_news_headlines(url)
    
    if headlines:
        print(f"\nFound {len(headlines)} headlines:\n")
        for i, headline in enumerate(headlines, 1):
            print(f"{i}. {headline}")
            print()
    else:
        print("No headlines found. Try a different URL or check your connection.")
    
    print("=" * 60)

if __name__ == "__main__":
    main()

# using beautifulsoup4 to scrape a webpage
# to extract the main text content
from bs4 import BeautifulSoup
import requests
from src.text_summarizer import summarize_text

def scraper(url):
    """Scrapes the main text content from a given URL."""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad responses
        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract text from paragraphs
        paragraphs = soup.find_all('p')
        main_text = ' '.join([para.get_text() for para in paragraphs])
        summary = summarize_text(main_text) if main_text else None
        return summary if summary else "No text content found."
    except requests.exceptions.RequestException as e:
        return f"Error fetching the URL: {e}"
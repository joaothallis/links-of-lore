import requests
from bs4 import BeautifulSoup
import sys

def fetch_title(url):
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        if soup.h1 and soup.h1.get_text(strip=True):
            return soup.h1.get_text(" ", strip=True)
        title = soup.title.string.strip() if soup.title and soup.title.string else ""
        return title
    except Exception as e:
        return f"Error fetching title: {e}"

def main():
    if len(sys.argv) != 2:
        print("Usage: python fetch_title.py <URL>")
        sys.exit(1)

    url = sys.argv[1]
    title = fetch_title(url)
    print(f"[{title}]({url})")

if __name__ == "__main__":
    main()


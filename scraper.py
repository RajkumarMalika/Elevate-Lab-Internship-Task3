import requests
from bs4 import BeautifulSoup
import datetime

URL = "https://www.bbc.com/news"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

print("Fetching news headlines from BBC News...")

try:
    # Send an HTTP GET request to the URL
    response = requests.get(URL, headers=headers)
    # Raise an exception for bad status codes (4xx or 5xx)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, 'html.parser')

    headline_elements = soup.find_all('h3', class_='gs-c-promo-heading__title')

    # Extract the text from each headline element
    headlines = [h.get_text(strip=True) for h in headline_elements]

    # Get the current date and time for the file header
    now = datetime.datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

    # Save the headlines to a .txt file
    file_name = "headlines.txt"
    with open(file_name, 'w', encoding='utf-8') as f:
        f.write(f"Top Headlines from BBC News ({timestamp})\n")
        f.write("=" * 40 + "\n\n")
        for index, title in enumerate(headlines):
            f.write(f"{index + 1}. {title}\n")

    print(f"✅ Success! {len(headlines)} headlines have been saved to {file_name}")

except requests.exceptions.RequestException as e:
    print(f"❌ Error fetching the URL: {e}")
except Exception as e:
    print(f"❌ An error occurred: {e}")
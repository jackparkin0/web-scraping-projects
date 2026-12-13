import random, requests
from bs4 import BeautifulSoup
UAS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
]
def scrape(url):
    headers = {"User-Agent": random.choice(UAS)}
    soup = BeautifulSoup(requests.get(url, headers=headers).text, "html.parser")
    return [el.get_text(strip=True) for el in soup.select("h2")]

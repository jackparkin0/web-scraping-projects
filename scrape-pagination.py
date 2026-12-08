import requests
from bs4 import BeautifulSoup
for page in range(1, 4):
    url = f"https://example.com/page/{page}"
    soup = BeautifulSoup(requests.get(url).text, "html.parser")
    for item in soup.select(".item"):
        print(item.get_text(strip=True))

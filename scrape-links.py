import requests
from bs4 import BeautifulSoup
res = requests.get("https://example.com")
soup = BeautifulSoup(res.text, "html.parser")
for a in soup.find_all("a"):
    print(a.get("href"))

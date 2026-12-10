import requests
headers = {"User-Agent": "Mozilla/5.0 (compatible; MyBot/1.0)"}
res = requests.get("https://example.com", headers=headers)
print(res.status_code, res.headers.get("content-type"))

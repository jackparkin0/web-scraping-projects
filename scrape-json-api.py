import requests
res = requests.get("https://api.github.com/users/octocat/repos")
for repo in res.json():
    print(repo["name"], repo["stargazers_count"])

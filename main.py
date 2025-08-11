import requests

response = requests.get("https://api.github.com")
print("GitHub API status code:", response.status_code)
print("Hello from Ivan's second commit!")

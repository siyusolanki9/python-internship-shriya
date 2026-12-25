
import requests
from bs4 import BeautifulSoup

url = input("Enter URL: ")

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(response.text, "html.parser")

h1 = soup.find_all("h1")
h2 = soup.find_all("h2")

print("\nH1 Headings:")
for heading in h1:
    print(heading.get_text(strip=True))

print("\nH2 Headings:")
for heading in h2:
    print(heading.get_text(strip=True))

print("\nTotal H1 Tags:", len(h1))

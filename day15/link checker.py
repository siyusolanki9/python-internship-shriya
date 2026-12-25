
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin

url = input("Enter URL: ")

response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

domain = urlparse(url).netloc

internal = 0
external = 0

for link in soup.find_all("a", href=True):
    full_url = urljoin(url, link["href"])
    link_domain = urlparse(full_url).netloc

    if link_domain == domain:
        internal += 1
    elif link_domain:
        external += 1

print("\n========== SEO AUDIT SUMMARY ==========")
print("Website URL:", url)
print("Total Links:", internal + external)
print("Internal Links:", internal)
print("External Links:", external)
print("=======================================")

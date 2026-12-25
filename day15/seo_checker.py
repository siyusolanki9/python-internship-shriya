
import requests
from bs4 import BeautifulSoup

url = input("Enter URL: ")

try:
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.string if soup.title else "Not Found"

    description = soup.find("meta", attrs={"name": "description"})
    description = description.get("content", "Not Found") if description else "Not Found"

    canonical = soup.find("link", rel="canonical")
    canonical = canonical.get("href", "Not Found") if canonical else "Not Found"

    robots = soup.find("meta", attrs={"name": "robots"})
    robots = robots.get("content", "Not Found") if robots else "Not Found"

    print("\n--- SEO REPORT ---")
    print("Title:", title)
    print("Description:", description)
    print("Canonical URL:", canonical)
    print("Robots:", robots)

except requests.RequestException as e:
    print("Error:", e)

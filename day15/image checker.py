
import requests
from bs4 import BeautifulSoup

url = input("Enter URL: ")

response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

images = soup.find_all("img")

print("\nTotal Images:", len(images))
print("\nImages with Missing or Empty Alt Text:")

count = 0

for img in images:
    alt = img.get("alt")

    if alt is None or alt.strip() == "":
        print(img.get("src", "Source not found"))
        count += 1

print("\nTotal Images Missing Alt Text:", count)


import requests
import csv
import time
import os
from bs4 import BeautifulSoup

# INSTALL PACKAGES
os.system("python -m pip install requests beautifulsoup4 -q")

# CREATE 20 URLS
website = "https://digitalrankweb.com"

urls = [
    website,
    website + "/about",
    website + "/contact",
    website + "/services",
    website + "/blog",
    website + "/seo",
    website + "/portfolio",
    website + "/careers",
    website + "/privacy-policy",
    website + "/terms",
    website + "/digital-marketing",
    website + "/web-development",
    website + "/social-media",
    website + "/content-marketing",
    website + "/keyword-research",
    website + "/local-seo",
    website + "/website-design",
    website + "/our-team",
    website + "/sitemap",
    website + "/products"
]

# CREATE urls.csv
with open("urls.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["url"])
    for url in urls:
        writer.writerow([url])

print("urls.csv created!")

# REQUEST HEADERS
headers = {"User-Agent": "Mozilla/5.0"}

results = []

# READ AND AUDIT URLS
with open("urls.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        url = row["url"]
        print("Auditing:", url)

        data = {
            "url": url,
            "status_code": "",
            "title": "",
            "title_length": 0,
            "meta_description": "",
            "description_length": 0,
            "h1_count": 0,
            "images_missing_alt": 0,
            "word_count": 0,
            "issues": "",
            "error": ""
        }

        issues = []

        try:
            response = requests.get(
                url, headers=headers, timeout=10
            )

            data["status_code"] = response.status_code

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            # TITLE
            title = soup.title.get_text(strip=True) if soup.title else ""
            data["title"] = title
            data["title_length"] = len(title)

            if len(title) < 30:
                issues.append("Title missing or too short")
            elif len(title) > 60:
                issues.append("Title too long")

            # META DESCRIPTION
            meta = soup.find("meta", attrs={"name": "description"})
            desc = meta.get("content", "").strip() if meta else ""

            data["meta_description"] = desc
            data["description_length"] = len(desc)

            if len(desc) < 70:
                issues.append("Description missing or too short")
            elif len(desc) > 160:
                issues.append("Description too long")

            # H1
            h1 = soup.find_all("h1")
            data["h1_count"] = len(h1)

            if len(h1) == 0:
                issues.append("Missing H1")
            elif len(h1) > 1:
                issues.append("Multiple H1")

            # IMAGE ALT
            images = soup.find_all("img")
            missing = sum(
                1 for img in images
                if not img.get("alt", "").strip()
            )

            data["images_missing_alt"] = missing

            if missing > 0:
                issues.append("Images missing alt")

            # WORD COUNT
            for tag in soup(["script", "style", "noscript"]):
                tag.decompose()

            text = soup.get_text(separator=" ", strip=True)
            data["word_count"] = len(text.split())

        except requests.exceptions.RequestException as e:
            data["error"] = str(e)
            issues.append("URL request failed")

        except Exception as e:
            data["error"] = str(e)
            issues.append("Audit error")

        data["issues"] = "; ".join(issues) if issues else "No issues"

        results.append(data)

        time.sleep(2)

# SAVE SEO AUDIT REPORT
fields = [
    "url", "status_code", "title", "title_length",
    "meta_description", "description_length",
    "h1_count", "images_missing_alt",
    "word_count", "issues", "error"
]

with open("seo_audit.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

print("\nSEO AUDIT COMPLETED!")
print("Total URLs:", len(results))
print("Report saved: seo_audit.csv")

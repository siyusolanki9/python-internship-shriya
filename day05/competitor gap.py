our_keywords = {
    "python", "java", "html", "css", "php",
    "seo", "digital marketing", "web design",
    "javascript", "mysql", "wordpress", "python course",
    "web development", "coding", "programming",
    "software", "android", "react", "django", "data science"
}

competitor_keywords = {
    "python", "java", "html", "seo", "php",
    "digital marketing", "blogging", "backlinks",
    "keyword research", "web design", "react",
    "online marketing", "google ads", "coding",
    "content writing", "wordpress", "mysql",
    "cloud computing", "machine learning", "python tutorial"
}

common = our_keywords & competitor_keywords

gap = competitor_keywords - our_keywords

our_only = our_keywords - competitor_keywords

print("Common Keywords:", common)
print("Our Keyword Gap:", gap)
print("Our Unique Keywords:", our_only)

print("Total Common Keywords:", len(common))
print("Total Keyword Gap:", len(gap))
print("Total Our Unique Keywords:", len(our_only))
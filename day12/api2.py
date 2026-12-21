
from api_utils import fetch_json

url = "https://jsonplaceholder.typicode.com/posts"

data = fetch_json(url)

if data is not None:
    print("First 5 Post Titles:")

    for post in data[:5]:
        print(post["title"])
else:
    print("Data not available!")

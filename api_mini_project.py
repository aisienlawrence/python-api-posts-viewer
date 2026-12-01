import requests

try:

    response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": 3})
    response.raise_for_status()  # Raise an exception for HTTP errors
    posts = response.json()
    for post in posts:
     print(f"Title: {post['title']}")
    print(f"Total posts retrieved: {len(posts)}")
except requests.exceptions.RequestException as error:
    print(f"API request failed: {error}")
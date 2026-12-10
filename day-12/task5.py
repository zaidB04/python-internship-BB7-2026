# Day 12 - Task 3: Get Post Details Using a Function

import requests


def get_post_details(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print("Unable to fetch post:", error)
        return None


# Test the function with post_id = 12
post = get_post_details(12)

if post is not None:
    print("Post Details:")
    print(post)

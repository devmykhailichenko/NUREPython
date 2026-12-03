import requests
from requests.exceptions import HTTPError

ALL_POSTS_URL = "https://jsonplaceholder.typicode.com/posts/675765765"

params = {
    "userId": 1,
    "postId": 2
}

headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
}

posts_response = requests.get(
    ALL_POSTS_URL,
    params=params,
    headers=headers
)

posts_data = posts_response.json()
posts_text = posts_response.text

print(
    posts_response.url,
    posts_response.status_code,
    posts_response.ok
)

def create_post(url):
    response_post = requests.post(url, json={
        "userId": 1,
        "title": "my first post",
        "body": "my first post body"
    })

    response_post.raise_for_status()

    print(
        response_post.json(),
        response_post.ok,
        response_post.status_code
    )

try:
    create_post("https://jsonplaceholder.typicode.com/posts/")
except HTTPError as e:
    print("POST ERROR", e)

#venv що таке, активація
#macos/linux source .venv/bin/activate
#windows PS .venv\Scripts\Activate.ps1
#windows cmd .venv\Scripts\activate.bat

#Як зберегти та відновити залежності проєкту?
#Відновлюємо залежності

#обробка помилок
#обробка помилок requests
def math_operation(num1, num2):
    if num2 == 0:
        raise ZeroDivisionError("division by zero")
    return num1 / num2


try:
    math_operation(78, 0)
except Exception as e:
    print(e)

try:
    result = 45 / 45
    number = int(45.4)
except Exception as error:
    print("ERROR found!", type(error))
else:
    print("All's good!")
finally:
    print("FINAL CALL")

print("END!")
import requests
from send_email import send_email


api_key = "91f84cb1c36a4e2cad1b2c5289d8f8c5"
url = ("https://newsapi.org/v2/top-headlines?country=us&category="
       "business&apiKey=91f84cb1c36a4e2cad1b2c5289d8f8c5&language=en")

request = requests.get(url)
content = request.json()


body = ""
for article in content["articles"]:
    if article["title"] is not None and article["description"] is not None:
        body = (" Subject : today news "+ body + article["title"] +
                "\n" + article["description"] +
                "\n" + article["url"] + 2 * "\n")


body = body.encode("utf-8")
send_email(message=body)
import requests


api_key = "91f84cb1c36a4e2cad1b2c5289d8f8c5"
url = ("https://newsapi.org/v2/top-headlines?country=us&category="
       "business&apiKey=91f84cb1c36a4e2cad1b2c5289d8f8c5")

request = requests.get(url)
content = request.json()

for article in content["articles"]:
    print("Title: ", article["title"])
    print("Description: ", article["description"])

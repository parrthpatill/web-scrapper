import requests
from bs4 import BeautifulSoup

## url of the article site
url = "https://edition.cnn.com/travel/article/scenic-airport-landings-2020/index.html"
r = requests.get(url)

## writing the html of the site to a html file
with open("file.html", "w") as f:
    f.write(r.text)

with open("file.html", "r") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")
print("TITLE: ", soup.find("h1").get_text(strip=True))
print("AUTHOR: ", soup.find("span", class_="byline__name vossi-byline__name").get_text(strip=True))

print("~"*100)
container = soup.find("div", class_="article__content")
paragraphs = container.find_all("p")
for paras in paragraphs:
    print(paras.get_text(strip=True))
    print()




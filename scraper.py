import requests
from bs4 import BeautifulSoup

def get_html(url):
    response = requests.get(url)

    if response.status_code == 200:
        return response.text
    else:
        print("Failed to fetch page")
        return None


def parse_data(html):
    soup = BeautifulSoup(html, "html.parser")

    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    data = []

    for quote, author in zip(quotes, authors):
        data.append({
            "Quote": quote.text,
            "Author": author.text
        })

    return data
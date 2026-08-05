import requests
from bs4 import BeautifulSoup
with open("scrap_data/quotes1.html",'r') as f:
    html_content = f.read()

url = "http://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.content, "lxml")
all_quotes = soup.select("div.quote")
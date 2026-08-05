import requests
from bs4 import BeautifulSoup
Page_count=1
while True:
    URL=f"https://quotes.toscrape.com/page/{Page_count}/"
    res=requests.get(URL)
    soup=BeautifulSoup(res.text,"lxml")
    quotes=soup.select("div.quote")
    if not quotes:
        print("no valid page anymore")
        break
    with open(f"scrap_data/quotes{Page_count}.html","w", encoding="utf-8") as f:
        f.write(res.text)
        print(f"Download data from page {Page_count}")
    Page_count += 1

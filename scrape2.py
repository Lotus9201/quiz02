import json
import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"

response = requests.get(URL)
response.raise_for_status() 

soup = BeautifulSoup(response.text, "lxml")

books = soup.find_all("article", class_="product_pod")

book_list = []

for book in books:
    try:
        title_tag = book.find("h3").find("a")
        
        title = (
        title_tag.get("title", "N/A")
        if title_tag 
        else "N/A"
        )

        price_tag = book.find("p", class_="price_color")
        price = (
            price_tag.get_text(strip=True)
            if price_tag
            else "N/A"
        )

        rating_tag = book.find("p", class_="star-rating")
        rating_classes = rating_tag.get("class", []) if rating_tag else []
        rating = (
            rating_classes[1]  #b4拆分["star-rating", "Two"]
            if len(rating_classes) > 1 
            else "N/A"
        )

        book_info = {
            "title": title,
            "price": price,
            "rating": rating
        }

        book_list.append(book_info)
    except Exception as e:
        print(f"發生錯誤：{e}")
        continue  # 出錯就跳過，不中斷整個程式



print(json.dumps(book_list, indent=2, ensure_ascii=False))


with open("travel_books.json", "w", encoding="utf-8") as f:
    json.dump(book_list, f, ensure_ascii=False, indent=2)

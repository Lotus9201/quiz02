import requests
import re


url = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"
response = requests.get(url)

if response.status_code == 200:
    html_content = response.text
else:
    print("Error: Failed to retrieve the webpage")
    exit()

pattern = r'£\d+\.\d{2}'
prices = re.findall(pattern, html_content)

print(prices)

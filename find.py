import requests
import pandas as pd
from bs4 import BeautifulSoup
import sqlite3

url = "https://books.toscrape.com"


response = requests.get(url, headers={
    'User-Agent': 'Mozilla/5.0'
})


print("Status:", response.status_code)

soup = BeautifulSoup(response.text, 'html.parser')

cards = soup.find_all('article', class_='product_pod')

data = []

for card in cards:
    
    title = card.h3.a['title']
    price = card.find('p', class_='price_color').text

    rating_tag = card.find('p', class_='star-rating')
    rating = rating_tag['class'][1] if rating_tag else "Unknown"

    data.append({
        'title': title,
        'price': price,
        'rating': rating
    })
df = pd.DataFrame(data)


df.to_csv('books.csv', index=False, encoding='utf-8')


df.to_excel('books.xlsx', index=False)


conn = sqlite3.connect('books.db')
df.to_sql('books', conn, if_exists='replace', index=False)
conn.close()

print("Scraping done. Files saved successfully.")
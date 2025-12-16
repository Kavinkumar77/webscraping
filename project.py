import requests
import pandas
import sqlite3
from bs4 import BeautifulSoup
url="http://books.toscrape.com"
response=requests.get(url)
# print(url)
# print(response.status_code)
# print(response.text)
soup=BeautifulSoup(response.text,'html.parser')#,lxml
books=soup.select('article.product_pod')
data=[]
for book in books:

    #Name using CSS selectors
    name=book.select_one('h3 a')['title']
    price=book.select_one('p.price_color').text
    rating=book.select_one('p.star-rating')['class'][1]
    print(f'\nName: {name},\nPrice: {price}, \nRating: {rating} stars')    
    data.append({
        'Name':name,
        'Price':price,
        'Rating':rating
    })

#Convert to Dataframe and save as CSV
df=pandas.DataFrame(data)
df.to_csv('books.csv',index=False,encoding='utf-8')
df.to_excel('books.xlsx',index=False)

conn=sqlite3.connect('books.db')
df.to_sql('books',conn,if_exists='replace',index=False)
conn.close()
print("\nData saved to books.csv, books.xlsx, and books.db")
print(df.head())
import pandas as pd
df=pd.read_csv('books.csv')
mapping={"One":1,"Two":2,"Three":3,"Four":4,"Five":5}
df['rating']=df['rating'].map(mapping)
df["price"]=df["price"].str.replace('Â£','').astype(float)
df.columns=df.columns.str.strip()
df["title"]=df["title"].str.strip()
df.drop_duplicates(inplace=True)
print(df.isnull().sum())
df.to_csv('clean_books.csv',index=False,encoding='utf-8')
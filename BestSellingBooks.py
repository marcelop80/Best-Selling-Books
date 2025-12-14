import pandas as pd
import kaggle

#kaggle.api.authenticate()

#kaggle.api.dataset_download_files("sootersaalu/amazon-top-50-bestselling-books-2009-2019", path=".", unzip=True)

df = pd.read_csv("bestsellers with categories.csv")
'''
print(df.head())

print(df.shape)

print(df.columns)

print(df.describe())
'''
# Data Cleaning
df.drop_duplicates(inplace=True)

# Rename columns for clarity
df.rename(columns={'Name':'Title', 'Year':'Publication_Year' ,'User Rating':'Rating'}, inplace=True)

#convert price to float
df['Price'] = df['Price'].astype(float)

#autors count
author_counts = df['Author'].value_counts()
print(author_counts)

#average rating by genre
avg_rating_by_genre = df.groupby('Genre')['Rating'].mean()
print(avg_rating_by_genre)

# Export top selling authors to a CSV file
author_counts.head(10).to_csv("top_authors.csv")

# Export average rating by genre to a CSV file
avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")
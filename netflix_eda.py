import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_titles.csv")

print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nMovies and TV Shows:")
print(df['type'].value_counts())

df['type'].value_counts().plot(kind='bar')
plt.title("Movies vs TV Shows")
plt.show()

top_countries = df['country'].value_counts().head(10)

top_countries.plot(kind='bar')
plt.title("Top 10 Countries")
plt.show()

df['release_year'].value_counts().sort_index().tail(20).plot()
plt.title("Content Release Trend")
plt.show()
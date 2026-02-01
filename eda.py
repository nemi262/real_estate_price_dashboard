import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("cleaned_real_estate.csv")

city_avg=df.groupby('city')['price'].mean().sort_values(ascending=False)
plt.figure(figsize=(10,6))
plt.bar(city_avg.index, city_avg.values, color='skyblue')
plt.title('Average House Prices by City')
plt.xlabel('City')
plt.ylabel('Average Price')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,6))
plt.scatter(df['sqft_living'], df['price'], alpha=0.5)
plt.title('Price vs. Square Footage')
plt.xlabel('Square Footage')
plt.ylabel('Price')
plt.show()

bedroom_prices = [df[df['bedrooms']==b]['price'] for b in sorted(df['bedrooms'].unique())]
plt.figure(figsize=(7,5))
plt.boxplot(bedroom_prices, labels=sorted(df['bedrooms'].unique()))
plt.title("Bedrooms vs Price")
plt.xlabel("Number of Bedrooms")
plt.ylabel("Price")
plt.show()

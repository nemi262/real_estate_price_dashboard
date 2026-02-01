import pandas as pd
df=pd.read_csv("indian_house_prices.csv")
print("First five rows of the dataset:" )
print(df.head())
print("Column names in the dataset:")
print(df.columns)
# Checking for missing values in each column
missing_values = df.isnull().sum()
print("Missing values in each column:")
print(missing_values)
#Create price per sq foot feature
df['price_per_sqft'] = df['price'] / df['sqft_living']
print("First five rows with the new 'price_per_sqft' feature:")
print(df[['price', 'sqft_living', 'price_per_sqft']].head())

df.to_csv("cleaned_real_estate.csv", index=False)
print("Cleaned dataset saved to 'cleaned_real_estate.csv'")

import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_real_estate.csv")

# Step 1: Calculate average price per sqft for each city
city_price = df.groupby('city')['price_per_sqft'].mean()

print("Average price per sqft by city:\n")
print(city_price)

# Step 2: Create prediction function
def predict_price(city, area):
    return city_price[city] * area

# Step 3: Test prediction
# print("\nPredicted price for 1200 sqft house in Mumbai:")
# print(predict_price("Mumbai", 1200))

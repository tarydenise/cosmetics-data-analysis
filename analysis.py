import pandas as pd

# Load the dataset
df = pd.read_csv('cosmetics.csv', encoding='latin1')

# Clean numeric columns
df['price'] = pd.to_numeric(df['price'], errors='coerce')
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# Clean number of ratings
df['noofratings'] = df['noofratings'].str.replace(',', '', regex=False)
df['noofratings'] = pd.to_numeric(df['noofratings'], errors='coerce')

# Drop rows missing price or rating
df = df.dropna(subset=['rating', 'price'])

# Keep only valid ratings between 0 and 5
df = df[(df['rating'] >= 0) & (df['rating'] <= 5)]

# Keep only brands with at least 5 products
brand_counts = df['brand'].value_counts()
df = df[df['brand'].isin(brand_counts[brand_counts >= 5].index)]

# Create a value score (higher rating + lower price = better value)
df['value_score'] = df['rating'] / df['price']

# Question 1: Highest average rating by brand
q1 = df.groupby('brand')['rating'].mean().sort_values(ascending=False)
print("\nQ1: Highest average rating by brand:")
print(q1.head(10).round(1))

# Question 2: Average price by brand (INR)
q2 = df.groupby('brand')['price'].mean().sort_values(ascending=False)
print("\nQ2: Average price by brand (INR):")
print(q2.head(10).round(2))

# Question 3: Top 3 best-value products per subcategory
q3 = (
    df.sort_values(['subcategory', 'value_score'], ascending=[True, False])
      .groupby('subcategory')
      .head(3)
)

# Sort final output for readability
q3 = q3.sort_values(['subcategory', 'value_score'], ascending=[True, False])

print("\nQ3: Top 3 Best Value Products by Subcategory:\n")

for subcat, group in q3.groupby('subcategory'):
    print(f"--- {subcat.upper()} ---")
    print(
        group[['product_name', 'brand', 'rating', 'price', 'value_score']]
        .round({'rating': 1, 'price': 2, 'value_score': 3})
    )
    print()

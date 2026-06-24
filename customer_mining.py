import pandas as pd
from sklearn.cluster import KMeans
import json
import os

# ── LOAD DATA ─────────────────────────────────
df = pd.read_csv("data/customers.csv")
print(f"✅ Loaded {len(df)} customer records")

# ── BASIC ANALYSIS ────────────────────────────
print("\n📊 Basic Analysis:")
print(f"Total Customers: {len(df)}")
print(f"Customers who bought: {len(df[df['bought'] == 'Yes'])}")
print(f"Customers who did not buy: {len(df[df['bought'] == 'No'])}")
print(f"Average Purchase Amount: ₹{df[df['bought'] == 'Yes']['purchase_amount'].mean():,.0f}")
print(f"Average Visits: {df['visits'].mean():.1f}")

# ── CITY WISE ANALYSIS ────────────────────────
print("\n🏙️ City-wise Purchases:")
city_analysis = df.groupby('city')['purchase_amount'].agg(['count', 'sum', 'mean'])
city_analysis.columns = ['Total Customers', 'Total Sales', 'Avg Purchase']
print(city_analysis)

# ── BRAND WISE ANALYSIS ───────────────────────
print("\n🚗 Brand-wise Popularity:")
brand_count = df['car_brand'].value_counts()
print(brand_count)

# ── CUSTOMER SEGMENTATION ─────────────────────
print("\n👥 Customer Segmentation:")
features = df[['purchase_amount', 'visits', 'age']]
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df['segment'] = kmeans.fit_predict(features)

segment_map = {
    df.groupby('segment')['purchase_amount'].mean().idxmax(): 'Premium Customer',
    df.groupby('segment')['purchase_amount'].mean().idxmin(): 'Budget Customer',
}
mid = [i for i in range(3) if i not in segment_map][0]
segment_map[mid] = 'Mid-Range Customer'
df['segment_name'] = df['segment'].map(segment_map)

print(df[['name', 'purchase_amount', 'visits', 'segment_name']].to_string(index=False))

# ── SAVE OUTPUT ───────────────────────────────
df.to_csv("data/customer_output.csv", index=False)
print("\n✅ Results saved to data/customer_output.csv")
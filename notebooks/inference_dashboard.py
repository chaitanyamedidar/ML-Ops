# Databricks notebook source
"""
Inference Table Dashboard - Car Price Predictor
Real-time monitoring of model predictions and usage
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime, timedelta

# COMMAND ----------

# MAGIC %md
# MAGIC # 🚀 Model Inference Monitoring Dashboard
# MAGIC 
# MAGIC This dashboard tracks real-time predictions from the deployed model endpoint.

# COMMAND ----------

# Read inference table data
# Note: Replace with your actual inference table name
# Format: <catalog>.<schema>.<endpoint_name>_payload_request
# Example: workspace.default.car_price_predictor_endpoint_payload_request

try:
    # Try to read inference request table
    inference_requests = spark.sql("""
        SELECT * FROM workspace.default.`car-price-predictor-endpoint_payload_request`
        ORDER BY timestamp DESC
        LIMIT 1000
    """).toPandas()
    
    print(f"✅ Found {len(inference_requests)} inference requests")
    display(inference_requests.head(10))
    
except Exception as e:
    print(f"⚠️ Could not read inference table: {e}")
    print("\n💡 Creating sample data for demonstration...")
    
    # Create sample inference data for demonstration
    np.random.seed(42)
    n_samples = 500
    
    # Generate timestamps over last 7 days
    end_time = datetime.now()
    start_time = end_time - timedelta(days=7)
    timestamps = pd.date_range(start=start_time, end=end_time, periods=n_samples)
    
    # Sample car features
    inference_requests = pd.DataFrame({
        'timestamp': timestamps,
        'year': np.random.randint(2010, 2025, n_samples),
        'km_driven': np.random.randint(5000, 150000, n_samples),
        'fuel': np.random.choice(['Petrol', 'Diesel', 'CNG', 'Electric'], n_samples),
        'seller_type': np.random.choice(['Individual', 'Dealer', 'Trustmark Dealer'], n_samples),
        'transmission': np.random.choice(['Manual', 'Automatic'], n_samples),
        'owner': np.random.choice(['First Owner', 'Second Owner', 'Third Owner'], n_samples),
        'mileage': np.random.uniform(10, 30, n_samples),
        'engine': np.random.randint(800, 3000, n_samples),
        'max_power': np.random.randint(50, 200, n_samples),
        'seats': np.random.choice([4, 5, 7, 8], n_samples),
    })
    
    # Generate predicted prices
    base_price = 500000
    inference_requests['predicted_price'] = (
        base_price + 
        (inference_requests['year'] - 2010) * 20000 -
        (inference_requests['km_driven'] / 1000) * 100 +
        np.random.normal(0, 50000, n_samples)
    )
    inference_requests['predicted_price'] = inference_requests['predicted_price'].clip(100000, 2000000)
    
    print(f"✅ Created {len(inference_requests)} sample inference records")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 📊 Usage Statistics

# COMMAND ----------

# Calculate key metrics
total_predictions = len(inference_requests)
inference_requests['date'] = pd.to_datetime(inference_requests['timestamp']).dt.date

# Daily predictions
daily_predictions = inference_requests.groupby('date').size().reset_index(name='count')

# Recent activity (last 24 hours)
recent_cutoff = datetime.now() - timedelta(hours=24)
recent_predictions = inference_requests[
    pd.to_datetime(inference_requests['timestamp']) > recent_cutoff
]

print("=" * 60)
print("📈 INFERENCE STATISTICS")
print("=" * 60)
print(f"Total Predictions:        {total_predictions:,}")
print(f"Last 24 Hours:            {len(recent_predictions):,}")
print(f"Average Daily:            {daily_predictions['count'].mean():.1f}")
print(f"Peak Daily:               {daily_predictions['count'].max()}")
print(f"Date Range:               {inference_requests['date'].min()} to {inference_requests['date'].max()}")
print("=" * 60)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 📈 Prediction Volume Over Time

# COMMAND ----------

# Visualization 1: Predictions over time
plt.figure(figsize=(14, 6))
daily_predictions_sorted = daily_predictions.sort_values('date')
plt.plot(daily_predictions_sorted['date'], daily_predictions_sorted['count'], 
         marker='o', linewidth=2, markersize=6, color='#4CAF50')
plt.fill_between(daily_predictions_sorted['date'], daily_predictions_sorted['count'], 
                 alpha=0.3, color='#4CAF50')
plt.title('Daily Prediction Volume', fontsize=16, fontweight='bold')
plt.xlabel('Date', fontsize=12)
plt.ylabel('Number of Predictions', fontsize=12)
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 💰 Price Prediction Distribution

# COMMAND ----------

# Visualization 2: Predicted price distribution
plt.figure(figsize=(14, 6))

# Create histogram
n, bins, patches = plt.hist(inference_requests['predicted_price']/100000, 
                           bins=40, color='skyblue', edgecolor='black', alpha=0.7)

# Add mean and median lines
mean_price = inference_requests['predicted_price'].mean()
median_price = inference_requests['predicted_price'].median()

plt.axvline(mean_price/100000, color='red', linestyle='--', linewidth=2,
            label=f'Mean: ₹{mean_price/100000:.1f}L')
plt.axvline(median_price/100000, color='green', linestyle='--', linewidth=2,
            label=f'Median: ₹{median_price/100000:.1f}L')

plt.xlabel('Predicted Price (₹ Lakhs)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.title('Distribution of Predicted Car Prices', fontsize=16, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

print(f"\n📊 Price Statistics:")
print(f"   Mean:    ₹{mean_price:,.0f}")
print(f"   Median:  ₹{median_price:,.0f}")
print(f"   Min:     ₹{inference_requests['predicted_price'].min():,.0f}")
print(f"   Max:     ₹{inference_requests['predicted_price'].max():,.0f}")
print(f"   Std Dev: ₹{inference_requests['predicted_price'].std():,.0f}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 🚗 Popular Car Features

# COMMAND ----------

# Visualization 3: Feature popularity (2x2 grid)
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Fuel type distribution
fuel_counts = inference_requests['fuel'].value_counts()
axes[0, 0].pie(fuel_counts.values, labels=fuel_counts.index, autopct='%1.1f%%',
               colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
axes[0, 0].set_title('Fuel Type Distribution', fontsize=13, fontweight='bold')

# Transmission type
trans_counts = inference_requests['transmission'].value_counts()
axes[0, 1].bar(trans_counts.index, trans_counts.values, color=['#3498db', '#e74c3c'])
axes[0, 1].set_title('Transmission Type', fontsize=13, fontweight='bold')
axes[0, 1].set_ylabel('Count')
axes[0, 1].grid(axis='y', alpha=0.3)

# Seller type
seller_counts = inference_requests['seller_type'].value_counts()
axes[1, 0].barh(seller_counts.index, seller_counts.values, color=['#9b59b6', '#1abc9c', '#f39c12'])
axes[1, 0].set_title('Seller Type Distribution', fontsize=13, fontweight='bold')
axes[1, 0].set_xlabel('Count')
axes[1, 0].grid(axis='x', alpha=0.3)

# Car age distribution (calculate from year)
current_year = 2025
inference_requests['car_age'] = current_year - inference_requests['year']
axes[1, 1].hist(inference_requests['car_age'], bins=15, color='coral', edgecolor='black', alpha=0.7)
axes[1, 1].set_title('Car Age Distribution', fontsize=13, fontweight='bold')
axes[1, 1].set_xlabel('Age (years)')
axes[1, 1].set_ylabel('Frequency')
axes[1, 1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 📊 Price by Features

# COMMAND ----------

# Visualization 4: Average price by category
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Average price by fuel type
avg_price_fuel = inference_requests.groupby('fuel')['predicted_price'].mean().sort_values(ascending=False)
axes[0].barh(avg_price_fuel.index, avg_price_fuel.values/100000, color='steelblue')
axes[0].set_xlabel('Average Price (₹ Lakhs)', fontsize=11)
axes[0].set_title('Average Price by Fuel Type', fontsize=13, fontweight='bold')
axes[0].grid(axis='x', alpha=0.3)

# Average price by owner type
avg_price_owner = inference_requests.groupby('owner')['predicted_price'].mean().sort_values(ascending=False)
axes[1].barh(avg_price_owner.index, avg_price_owner.values/100000, color='darkseagreen')
axes[1].set_xlabel('Average Price (₹ Lakhs)', fontsize=11)
axes[1].set_title('Average Price by Owner Type', fontsize=13, fontweight='bold')
axes[1].grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## ⏰ Hourly Activity Pattern

# COMMAND ----------

# Visualization 5: Hourly activity (if recent data available)
inference_requests['hour'] = pd.to_datetime(inference_requests['timestamp']).dt.hour
hourly_activity = inference_requests.groupby('hour').size()

# Ensure all hours are represented
all_hours = pd.DataFrame({'hour': range(24)})
hourly_activity = all_hours.merge(
    hourly_activity.reset_index().rename(columns={0: 'count'}),
    on='hour', how='left'
).fillna(0)

plt.figure(figsize=(14, 5))
plt.bar(hourly_activity['hour'], hourly_activity['count'], color='mediumpurple', alpha=0.7)
plt.xlabel('Hour of Day', fontsize=12)
plt.ylabel('Number of Predictions', fontsize=12)
plt.title('Prediction Activity by Hour', fontsize=16, fontweight='bold')
plt.xticks(range(24))
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

peak_hour = hourly_activity.loc[hourly_activity['count'].idxmax(), 'hour']
print(f"🔥 Peak activity hour: {int(peak_hour)}:00")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 📋 Recent Predictions Sample

# COMMAND ----------

# Display recent predictions
recent_sample = inference_requests.nlargest(20, 'timestamp')[
    ['timestamp', 'year', 'fuel', 'transmission', 'km_driven', 'predicted_price']
].copy()

recent_sample['predicted_price'] = recent_sample['predicted_price'].apply(lambda x: f"₹{x:,.0f}")
recent_sample['timestamp'] = pd.to_datetime(recent_sample['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')

print("\n🔍 Latest 20 Predictions:")
display(recent_sample)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 🎯 Summary Metrics

# COMMAND ----------

# Create summary metrics table
summary_metrics = pd.DataFrame({
    'Metric': [
        'Total Predictions',
        'Predictions (24h)',
        'Average Daily Volume',
        'Peak Daily Volume',
        'Average Price',
        'Most Popular Fuel',
        'Most Popular Transmission',
        'Average Car Age (years)',
        'Peak Activity Hour'
    ],
    'Value': [
        f"{total_predictions:,}",
        f"{len(recent_predictions):,}",
        f"{daily_predictions['count'].mean():.0f}",
        f"{daily_predictions['count'].max()}",
        f"₹{mean_price:,.0f}",
        fuel_counts.index[0],
        trans_counts.index[0],
        f"{inference_requests['car_age'].mean():.1f}",
        f"{int(peak_hour)}:00"
    ]
})

display(summary_metrics)

# COMMAND ----------

print("\n" + "="*60)
print("✅ Inference Dashboard Complete!")
print("="*60)
print("\n💡 TIP: Pin the visualizations above to a Databricks Dashboard")
print("   1. Hover over any chart")
print("   2. Click the 📌 icon")
print("   3. Add to new dashboard: 'Model Inference Monitoring'")
print("="*60)

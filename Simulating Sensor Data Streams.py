#Importing Important Libraries for the program
import random as ran
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
#The Function is for getting a random data similar to data provided by sensors for program testing
def generate_sensor_data():
    data={'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'temperature_c': round(ran.uniform(20.0, 35.0), 2),
        'humidity_percent': round(ran.uniform(30.0, 90.0), 2),
        'light_lux': round(ran.uniform(100, 1000), 2)
        }
    return data
# Create an empty list to store data
data_stream = []
# Generate 60 sensor readings
print("Collecting 60 sensor readings...")
for i in range(60):
    reading = generate_sensor_data()
    data_stream.append(reading)
    time.sleep(0.1)
# Convert to DataFrame for easier analysis
df = pd.DataFrame(data_stream)
print(f"\nDataFrame created!")
print(f"Shape: {df.shape} (rows, columns)")
print(f"\nFirst 5 rows:")
print(df.head())
print("\nDataFrame statistics:")
print(df.describe())
# Create a figure with multiple subplots
fig, axes = plt.subplots(3, 1, figsize=(12, 8))
# Plot 1: Temperature over time
axes[0].plot(range(len(df)), df['temperature_c'], marker='o', color='red', label='Temperature')
axes[0].set_ylabel('Temperature (°C)', fontsize=11)
axes[0].set_title('Simulated Sensor Data Stream', fontsize=13, fontweight='bold')
axes[0].grid(True, alpha=0.3)
axes[0].legend()
# Plot 2: Humidity over time
axes[1].plot(range(len(df)), df['humidity_percent'], marker='s', color='blue', label='Humidity')
axes[1].set_ylabel('Humidity (%)', fontsize=11)
axes[1].grid(True, alpha=0.3)
axes[1].legend()
# Plot 3: Light intensity over time
axes[2].plot(range(len(df)), df['light_lux'], marker='^', color='orange', label='Light')
axes[2].set_xlabel('Reading Number', fontsize=11)
axes[2].set_ylabel('Light (lux)', fontsize=11)
axes[2].grid(True, alpha=0.3)
axes[2].legend()
plt.tight_layout()
plt.show()
print("✅ Plots generated successfully!")
# Save the DataFrame to a CSV file
filename = 'simulated_sensor_data.csv'
df.to_csv(filename, index=False)
print(f"✅ Data saved to '{filename}'")
print(f"📝 Total records saved: {len(df)}")
print(f"📋 Columns: {', '.join(df.columns)}")
# Calculate basic statistics
print("📊 Data Analysis:")
print("=" * 50)

print(f"\nTemperature:")
print(f"  Min: {df['temperature_c'].min()}°C")
print(f"  Max: {df['temperature_c'].max()}°C")
print(f"  Mean: {df['temperature_c'].mean():.2f}°C")

print(f"\nHumidity:")
print(f"  Min: {df['humidity_percent'].min()}%")
print(f"  Max: {df['humidity_percent'].max()}%")
print(f"  Mean: {df['humidity_percent'].mean():.2f}%")

print(f"\nLight Intensity:")
print(f"  Min: {df['light_lux'].min()} lux")
print(f"  Max: {df['light_lux'].max()} lux")
print(f"  Mean: {df['light_lux'].mean():.2f} lux")
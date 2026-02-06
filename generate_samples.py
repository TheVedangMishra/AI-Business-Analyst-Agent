import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

# Create directory
output_dir = "data/samples/multi_file_test"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

regions = ["North", "South", "East", "West"]
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]

start_date = datetime(2024, 1, 1)

for i in range(10):
    # Generate data for 10 distinct periods (e.g., 10 weeks)
    week_start = start_date + timedelta(weeks=i)
    data = []
    
    for _ in range(20): # 20 records per file
        date = week_start + timedelta(days=np.random.randint(0, 7))
        product = np.random.choice(products)
        region = np.random.choice(regions)
        quantity = np.random.randint(1, 5)
        
        price_map = {"Laptop": 1200, "Mouse": 25, "Keyboard": 45, "Monitor": 300, "Headphones": 80}
        sales = price_map[product] * quantity
        profit = sales * 0.15 # 15% profit margin
        
        data.append([date.strftime("%Y-%m-%d"), product, region, sales, quantity, round(profit, 2)])
    
    df = pd.DataFrame(data, columns=["Date", "Product", "Region", "Sales", "Quantity", "Profit"])
    
    filename = f"{output_dir}/sales_week_{i+1}.csv"
    df.to_csv(filename, index=False)
    print(f"Created {filename}")

print("Done creating 10 sample files.")

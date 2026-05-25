import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/supply_chain_data.csv")

defect_by_product = df.groupby('Product type')['Defect rates'].mean()

print(defect_by_product)

plt.figure(figsize=(8,5))

defect_by_product.plot(kind='bar', color='red')

plt.title('Average Defect Rate by Product Type')

plt.xlabel('Product Type')

plt.ylabel('Defect Rate')

plt.show()

shipping_cost_by_mode = df.groupby('Transportation modes')['Shipping costs'].mean()

print(shipping_cost_by_mode)

plt.figure(figsize=(8,5))

shipping_cost_by_mode.plot(kind='bar', color='purple')

plt.title('Average Shipping Cost by Transportation Mode')

plt.xlabel('Transportation Mode')

plt.ylabel('Average Shipping Cost')

plt.show()

leadtime_by_supplier = df.groupby('Supplier name')['Lead times'].mean()

print(leadtime_by_supplier)

leadtime_by_supplier = df.groupby('Supplier name')['Lead times'].mean().sort_values(ascending=False)

print(leadtime_by_supplier)

plt.figure(figsize=(8,5))

leadtime_by_supplier.plot(kind='bar', color='green')

plt.title('Average Lead Time by Supplier')

plt.xlabel('Supplier')

plt.ylabel('Lead Time')

plt.show()

shipping_time_by_mode = df.groupby('Transportation modes')['Shipping times'].mean().sort_values(ascending=False)

print(shipping_time_by_mode)

plt.figure(figsize=(8,5))

shipping_time_by_mode.plot(kind='bar', color='orange')

plt.title('Average Shipping Time by Transportation Mode')

plt.xlabel('Transportation Mode')

plt.ylabel('Shipping Time')

plt.show()

total_revenue = df['Revenue generated'].sum()

total_products_sold = df['Number of products sold'].sum()

average_defect_rate = df['Defect rates'].mean()

average_shipping_cost = df['Shipping costs'].mean()

average_lead_time = df['Lead times'].mean()

print("EXECUTIVE KPI SUMMARY")
print("----------------------")

print("Total Revenue:", total_revenue)

print("Total Products Sold:", total_products_sold)

print("Average Defect Rate:", average_defect_rate)

print("Average Shipping Cost:", average_shipping_cost)

print("Average Lead Time:", average_lead_time)

df.to_csv("data/clean_supply_chain_data.csv", index=False)
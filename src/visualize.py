
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("output/cleaned_sales.csv")

# Revenue by product
product_sales = df.groupby("product")["total_sales"].sum()

plt.figure(figsize=(9, 5))
product_sales.plot(kind="bar")

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("output/revenue_by_product.png")
plt.show()

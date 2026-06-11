import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sales = {
    'Month':['Jan','Feb','Mar','Apr','May','Jun'],
    'Sales':[20000,25000,30000,28000,35000,40000],
    'Profit':[5000,7000,9000,8000,12000,15000]
}

df = pd.DataFrame(sales)

print("\nSales Data:")
print(df)

# Sales Chart
plt.figure(figsize=(8,5))
sns.barplot(x='Month', y='Sales', data=df)
plt.title("Monthly Sales Analysis")
plt.show()

# Profit Chart
plt.figure(figsize=(8,5))
sns.lineplot(x='Month', y='Profit', data=df)
plt.title("Monthly Profit Analysis")
plt.show()

# Sales Distribution
plt.figure(figsize=(6,6))
plt.pie(df['Sales'], labels=df['Month'], autopct='%1.1f%%')
plt.title("Sales Distribution")
plt.show()
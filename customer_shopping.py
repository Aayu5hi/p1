import numpy as np
import pandas as pd

df=pd.read_csv("shopping_trends.csv")  # READ /Users/pramodsarai/Desktop/labs sem 4/introtoaiml/shopping_trends.csv

head=df.head(10)

print("\n Number of rows and columns:")
print(df.shape)

print("\n Coloumns names:")
cols=df.columns
print(cols)

print("\n Data types of all attributes:")
print(df.dtypes)

print("\n First 10 Records:")
print(head)

print("\n Last 10 Rows:")
print(df.tail(10))

print("\n Index:")
print(df.index)

print("\n info():")
print(df.info())

print("\n count of values in each Coloumn:")
print(df.count()) # no of values in each col

#print("\n count:")
#print(df.count) # this is just a function bound to this dataframe that its printing
#PART-B

print(df.isnull().sum())

print(df.describe())

print("\n Average purchase amount: ", df["Purchase Amount (USD)"].mean())
print("\n Min purchase amount: ", df["Purchase Amount (USD)"].min())
print("\n Max purchase amount: ", df["Purchase Amount (USD)"].max())

print("\n Number of customers of each gender: ", df["Gender"].value_counts())

print("\n Most frequently purchased product category:", df["Category"].value_counts().idxmax())


# PART-C

print("\n PART-C: DATA SELECTION USING loc AND iloc")


print("\n First five records using iloc:")

print(df.iloc[:5])


print("\n Records from rows 20-30 and columns 2-6 using iloc:")

print(df.iloc[20:31, 2:7])


print("\n Customers whose location is California:")

print(df.loc[df["Location"] == "California"])


print("\n Gender, Age and Purchase Amount:")

print(df.loc[:, ["Gender", "Age", "Purchase Amount (USD)"]])


# PART-D

print("\n PART-D: DATA ANALYSIS")


print("\n Average purchase amount by gender:")

print(df.groupby("Gender")["Purchase Amount (USD)"].mean())


print("\n Top 5 customers with highest purchase amounts:")

print(df.nlargest(5, "Purchase Amount (USD)"))


print("\n Average review rating for each product category:")

print(df.groupby("Category")["Review Rating"].mean())


print("\n Average purchase amount by season:")

print(df.groupby("Season")["Purchase Amount (USD)"].mean())


print("\n Total sales by season:")

print(df.groupby("Season")["Purchase Amount (USD)"].sum())


print("\n Season generating highest sales:")

print(df.groupby("Season")["Purchase Amount (USD)"].sum().idxmax())


print("\n Average purchase amount for customers using promo codes:")

print(df.groupby("Promo Code Used")["Purchase Amount (USD)"].mean())


print("\n Purchase amount comparison between customers using and not using promo codes:")

promo_average=df.groupby("Promo Code Used")["Purchase Amount (USD)"].mean()

print(promo_average)

if promo_average["Yes"] > promo_average["No"]:
    print("\n Customers using promo codes spend more.")
else:
    print("\n Customers not using promo codes spend more.")


# PART-E

print("\n PART-E: NUMPY OPERATIONS")


purchase_amount=np.array(df["Purchase Amount (USD)"])


print("\n Purchase Amount NumPy Array:")

print(purchase_amount)


print("\n Mean purchase amount:")

print(np.mean(purchase_amount))


print("\n Median purchase amount:")

print(np.median(purchase_amount))


print("\n Standard deviation of purchase amount:")

print(np.std(purchase_amount))


print("\n Variance of purchase amount:")

print(np.var(purchase_amount))


print("\n Highest purchase amount:")

print(np.max(purchase_amount))


print("\n Lowest purchase amount:")

print(np.min(purchase_amount))


customer_ages=np.array(df["Age"])


print("\n Customer Ages NumPy Array:")

print(customer_ages)


print("\n Youngest customer:")

print(np.min(customer_ages))


print("\n Oldest customer:")

print(np.max(customer_ages))


print("\n Average age:")

print(np.mean(customer_ages))


# PART-F

print("\n PART-F: DATA TRANSFORMATION")


# Creating Discount Value

df["Discount Value"]=np.where(
    df["Discount Applied"]=="Yes",
    df["Purchase Amount (USD)"]*0.10,
    0
)


print("\n Discount Value:")

print(df["Discount Value"])


# Creating Net Purchase Amount

df["Net Purchase Amount"]=df["Purchase Amount (USD)"]-df["Discount Value"]


print("\n Net Purchase Amount:")

print(df[["Purchase Amount (USD)", "Discount Value", "Net Purchase Amount"]])


# Creating Spending Category

df["Spending Category"]=np.where(
    df["Purchase Amount (USD)"] < 30,
    "Low Spender",
    np.where(
        df["Purchase Amount (USD)"] <= 70,
        "Medium Spender",
        "High Spender"
    )
)


print("\n Spending Category:")

print(df[["Purchase Amount (USD)", "Spending Category"]])


print("\n Number of customers in each spending category:")

print(df["Spending Category"].value_counts())
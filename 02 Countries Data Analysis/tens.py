import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("countries.csv")
"""
print(df.head())
print(df.shape)
print(df.describe())
print("Empty Values: ", df.isna().sum().sum()) #iki defa sum olunca boş değerlerin kaç tane olduğu
"""

df[df["Agriculture"].isna()] = df[df["Agriculture"].isna()].fillna(0)
print(df[df["Agriculture"].isnull()]["Country"])

df.groupby("Region")["Literacy (%)"].mean().sort_values(ascending=False)
df["Literacy (%)"] = df["Literacy (%)"].fillna(df.groupby("Region")["Literacy (%)"].transform("mean"))
print(df.isna().sum())

df["Climate"] = df["Climate"].fillna(df.groupby("Region")["Climate"].transform("mean"))
print(df.isna().sum())

df["Service"] = df["Service"].fillna(df.groupby("Region")["Service"].transform("mean"))
print(df.isna().sum())
print(df.isna().sum().sum())

print(df[df.isnull().any(axis = 1)])


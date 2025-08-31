import cv2
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import cv2

df = pd.read_csv("Ames_raw_data.csv")
print(df.head())

#print(df.info())
#print(df.describe())

print(df.corr(numeric_only = True)["SalePrice"].sort_values(ascending =  False))


sns.scatterplot(data = df, x = "Gr Liv Area", y ="SalePrice", alpha = 0.3)
plt.show()

print(df[(df["Gr Liv Area"] > 4000) & (df["SalePrice"] < 400000)])

sns.scatterplot(data = df, x = "Overall Qual", y = "SalePrice")
plt.show()

df = df.drop("PID", axis = 1)

def missing(df):
    percentile = df.isnull().sum() * 100 / len(df)
    percentile = percentile[percentile > 0].sort_values()

    return percentile
missing_data = missing(df)
sns.barplot(x = missing_data.index, y = missing_data)
plt.xticks(rotation = 90)
plt.show()

print(missing_data[missing_data < 3].index)
df.dropna(subset = ['Total Bsmt SF', 'Bsmt Unf SF', 'BsmtFin SF 2', 'Electrical',
       'BsmtFin SF 1', 'Garage Area', 'Garage Cars', 'Bsmt Full Bath',
       'Bsmt Half Bath', 'Mas Vnr Area', 'Bsmt Qual', 'Bsmt Cond',
       'BsmtFin Type 1', 'BsmtFin Type 2', 'Bsmt Exposure'], inplace = True)

missing_data = missing(df)
sns.barplot(x = missing_data.index, y = missing_data)
plt.xticks(rotation = 90)
plt.show()

print(missing_data[missing_data < 99.9].index)

df.drop(['Fireplace Qu','Fence',
       'Alley', 'Misc Feature', 'Pool QC'])

df.fillna({
    "Garage Type" : "None",
    "Garage Area" : "None",
    "Garage Qual" : "None",
    "Garage Cond" : "None"
    }, inplace = True)

df.fillna({
    "Garage Yr Blt" : 0,
    "Lot Frontage" : 0
}, inplace = True)

print(df.isna().sum().sum())
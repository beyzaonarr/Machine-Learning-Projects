import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("countries.csv")
df[df["Agriculture"].isna()] = df[df["Agriculture"].isna()].fillna(0)

df.groupby("Region")["Literacy (%)"].mean().sort_values(ascending=False)
df["Literacy (%)"] = df["Literacy (%)"].fillna(df.groupby("Region")["Literacy (%)"].transform("mean"))
df["Climate"] = df["Climate"].fillna(df.groupby("Region")["Climate"].transform("mean"))

plt.figure(figsize = (10,7))
sns.boxplot(x="Region", y ="Population", data = df)
plt.yscale("log")
plt.xticks(rotation = 90);
plt.show()

sns.countplot(x="Region", data = df)
plt.xticks(rotation = 90);
plt.show()

region = df["Region"].value_counts()

ax = sns.barplot(x=region.index, y = region.values)
plt.xlabel("Region")
plt.ylabel("Num of Countries")

plt.xticks(rotation = 90);

for i in ax.containers:
    ax.bar_label(i,) #barplotta grafikte kutucuğun üzerine sayıyı yazdırabiliyoruz

plt.show()

plt.figure(figsize = (12,8))
sns.scatterplot(x="Birthrate", y = "Population", data = df, hue = "Region", s = 60)
plt.show()

sns.barplot(data = df, x ="Region", y="GDP ($ per capita)")
plt.xticks(rotation = 90);

sns.scatterplot(data = df, x="Infant mortality (per 1000 births)",
                y = "GDP ($ per capita)", hue = "Region")


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("countries.csv")
df[df["Agriculture"].isna()] = df[df["Agriculture"].isna()].fillna(0)

df.groupby("Region")["Literacy (%)"].mean().sort_values(ascending=False)
df["Literacy (%)"] = df["Literacy (%)"].fillna(df.groupby("Region")["Literacy (%)"].transform("mean"))
df["Climate"] = df["Climate"].fillna(df.groupby("Region")["Climate"].transform("mean"))

fig, axes = plt.subplots(nrows = 3, ncols = 3, figsize = (20,20))
plt.subplots_adjust(hspace = 0.60)

corr_to_gdp = pd.Series().astype(float) #corelation of columns to GDP
for col in df.columns.values[2:]:
    if((col != "GDP ($ per capita)") & (col != "Climate")):
        corr_to_gdp[col] = df["GDP ($ per capita)"].corr(df[col])

abs_corr_to_gdp = corr_to_gdp.abs().sort_values(ascending = False)

corr_to_gdp = corr_to_gdp.loc[abs_corr_to_gdp.index]

for i in range(3): #this is plot
    for j in range(3):
        sns.regplot(x = corr_to_gdp.index.values[i*3+j], y = "GDP ($ per capita)", data = df,
                    ax = axes[i,j], fit_reg = False, marker = "o")
        title = "Correlation : " + str((corr_to_gdp.iloc[i*3+j]))
        axes[i,j].set_title(title)
plt.show()



















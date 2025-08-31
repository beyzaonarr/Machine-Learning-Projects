import plotly.graph_objs as go
from plotly.offline import init_notebook_mode, iplot
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("countries.csv")
df[df["Agriculture"].isna()] = df[df["Agriculture"].isna()].fillna(0)

df.groupby("Region")["Literacy (%)"].mean().sort_values(ascending=False)
df["Literacy (%)"] = df["Literacy (%)"].fillna(df.groupby("Region")["Literacy (%)"].transform("mean"))
df["Climate"] = df["Climate"].fillna(df.groupby("Region")["Climate"].transform("mean"))

choropleth_trace = dict(type = "choropleth",
            locations = df.Country,
            locationmode = "country names", z = df["GDP ($ per capita)"],
            text = df.Country, colorbar = {"title": "GDP ($ per capita)"},
            colorscale="magma", reversescale = True)

layout = dict(title = "GDP ($ per capita)",
              geo = dict(showframe = False, projection = {"type":"natural earth"}))

choromap = go.Figure(data = [choropleth_trace], layout = layout)
choromap.show()

choropleth_trace = dict(type = "choropleth",
            locations = df.Country,
            locationmode = "country names", z = df["Population"],
            text = df.Country, colorbar = {"title": "Population"},
            colorscale="magma", reversescale = True)

layout = dict(title = "Population",
              geo = dict(showframe = False, projection = {"type":"natural earth"}))

choromap = go.Figure(data = [choropleth_trace], layout = layout)
choromap.show()
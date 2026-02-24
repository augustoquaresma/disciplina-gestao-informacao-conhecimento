import pandas as pd

url = "https://raw.githubusercontent.com/datasets/population/master/data/population.csv"
df = pd.read_csv(url)

df.head()

df_brasil = df[df['Country Name'] == 'Brazil']
df_brasil = df_brasil[['Year', 'Value']]
df_brasil.columns = ['Ano', 'Populacao']
df_brasil.head()

df_brasil.isnull().sum()


df_brasil.to_csv("populacao_tratada.csv", index=False)

import sqlite3

conn = sqlite3.connect("prefeitura.db")
df_brasil.to_sql("populacao", conn, if_exists="replace", index=False)
conn.close()

import matplotlib.pyplot as plt

plt.figure()
plt.plot(df_brasil['Ano'], df_brasil['Populacao'])
plt.title("Evolução da População Brasileira")
plt.xlabel("Ano")
plt.ylabel("População")
plt.show()

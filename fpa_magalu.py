import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt


ticker_symbol = "MGLU3.SA"
start_date = "2023-01-01"
end_date = "2024-12-13"

data = yf.download(ticker_symbol, start=start_date, end=end_date)

print(data.head())

max_val = data["Close"].max()
min_val = data["Close"].min()
mean_val = data["Close"].mean()

print(f"Máxima: R$ {max_val.iloc[0]:.2f}")
print(f"Minima: R$ {min_val.iloc[0]:.2f}")
print(f"Média: R$ {mean_val.iloc[0]:.2f}")


max_index = data["Close"].idxmax()
min_index = data["Close"].idxmin()
print(f"Data Máxima: {max_index.iloc[0].strftime('%d/%m/%Y')}")
print(f"Data Minima: {min_index.iloc[0].strftime('%d/%m/%Y')}")

data.plot(y='Close')
plt.show()

df_export = data.copy()
df_export.columns = ['_'.join(col).strip() for col in df_export.columns]
df_export = df_export.reset_index()
df_export = df_export[['Date', 'Close_MGLU3.SA']]
df_export.columns = ['Data', 'Preco_Fechamento']
df_export['Preco_Fechamento'] = df_export['Preco_Fechamento'].round(2)
df_export['Data'] = df_export['Data'].dt.strftime('%Y-%m-%d')
df_export.to_csv('magalu.csv', index=False, decimal=',', sep=';')
print(df_export.head())
import sqlite3
import pandas as pd
import numpy as np

conn = sqlite3.connect('weather.db')

df= pd.read_csv('india_weather.csv', low_memory = False)


df.to_sql('weather', conn , if_exists = 'replace', index = False)


print(df.columns)
print('weather database is created')


df = pd.read_sql("SELECT * FROM weather", conn)

df['Date'] = pd.to_datetime(df['Date'], errors = 'coerce')

df['month_name'] = df['Date'].dt.month_name()

print(df.describe)

print(df.groupby('City')['Temperature_Avg (°C)'].mean().sort_values(ascending= False))
print(df.groupby('City')['AQI'].mean().sort_values(ascending= True))
print(df.groupby('month_name')['Temperature_Avg (°C)'].mean().sort_values(ascending= True))
print(df.groupby('City')['Rainfall (mm)'].sum().sort_values(ascending= False))
conn.close()

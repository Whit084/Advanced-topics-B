import pandas as pd

#import the file from google drive
from google.colab import drive
drive.mount('/content/drive')

#stores the file as a string
dataset = '/content/drive/MyDrive/austin_weather.csv'

#imports dataset into Panda's Dataframe
df = pd.read_csv(dataset)

nv = df[['Date', 'TempAvgF']].isnull().sum()
print (nv)

df['Tem'] = pd.to_numeric(df['TempAvgF'], errors='coerce')
mv = df['Tem'].isna().sum()
print(mv)
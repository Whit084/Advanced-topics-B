import json
import pandas as pd
import numpy as np #used for maths
from sklearn.impute import SimpleImputer
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
#import the file from google drive
from google.colab import drive
drive.mount('/content/drive')

#stores the file as a string
dataset = '/content/drive/MyDrive/austin_weather.csv'

#imports dataset into Panda's Dataframe
df = pd.read_csv(dataset)

#excludes all column except the date and temperature
df = df[['Date', 'TempAvgF']]

#create columns in the dataset for the month and year
df['year'] = [int(dt[:4]) for dt in df.Date]
df['month'] = [int(dt[5:7]) for dt in df.Date]

#selects the first 365 rows of the dataframe and stores them as a variable
year1 = df[:365]

#filter for 25-day moving average
win = 25
rolling = year1.TempAvgF.rolling(win).mean();

#Plot the raw data, the moving average signal, and
#the x-axis should be the year's calendar day
figuree = plt.figure(figsize=(10,7))
xaxis = figuree.add_axes([1, 1, 1, 1]);
xaxis.scatter(range(1, 366), year1.TempAvgF, label='Raw Data');
xaxis.plot(range(1, 366), rolling, c='r', label=f'{win} day moving avg');
xaxis.set_title('Measurements of the Daily Mean Temperature')
xaxis.set_xlabel('day')
xaxis.set_ylabel('Temp (F)')
xaxis.set_xticks(range(1, 366, 10))
xaxis.legend();

model = LinearRegression()
model

#creates a new column listing day of the year
year1.loc[:,'DayOFYear'] = [i + 1 for i in year1.index]

#creates a straight line (y=mx+c)
model.fit(year1.DayOFYear.values.reshape((-1, 1)), year1.TempAvgF)

#print model parameters
print(f'm = {model.coef_[0]}') #prints the rate of temp change per day
print(f'c = {model.intercept_}') #temperature when day = 0
print('Model Explanation')
print(f'y = {model.coef_[0]:0.4}x + {model.intercept_:0.4f}')

#trendline values calculated using first, middle and last values
tx = np.array([1, 182.5, 365])
ty = model.predict(tx.reshape((-1, 1)))
ty

#Plot the numbers along the trendline.
figuree = plt.figure(figsize=(10,7))
xaxis = figuree.add_axes([1, 1, 1, 1]);
xaxis.scatter(range(1, 366), year1.TempAvgF, label='Raw Data');
xaxis.plot(year1.DayOFYear, rolling, c='r', label=f'{win} day moving avg');
xaxis.plot(tx, ty, c='k', label='Model:Predicted trendline')
xaxis.set_title('Measurements of the Daily Mean Temperature')
xaxis.set_xlabel('day')
xaxis.set_ylabel('Temp (F)')
xaxis.set_xticks(range(1, 366, 10)) # Corrected line: changed 'xaxis,set_xticks' to 'xaxis.set_xticks' and added step for clarity
xaxis.legend();
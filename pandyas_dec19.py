# -*- coding: utf-8 -*-
"""
Created on Fri Dec 19 18:23:02 2025

@author: vijay
"""

import pandas as pd

df = pd.read_excel(r'C:\Users\vijay\Desktop\Sridhar\GenAi\Material\Python\data.xlsx')
df
df.shape
df.columns
len(df.columns)
len(df)
df.isnull()
df.isna()
df.isnull().sum()
df.info()
df[:]
reverse = df[::-1]
df.head() # display only top 5 rows
df.tail() # display only last 5 rows
df[0:200:30]
# slicing in pandas
df['CountryName']
df[['CountryName','CountryCode']]
    pd.__version_
df.dtypes
#split data into numerical and catagorical part
df.head(2)
df_num=df[['BirthRate','InternetUsers']]
df_cat = df[['CountryName','CountryCode']]
df_cat

print(len(df.columns))
print(len(df_num.columns))
print(len(df_cat.columns))

# descriptive stats

df.describe() # always gives numerical data information and skips catgeorical data if any

df_num.describe().transpose()
df_cat.describe()

# change columns or attribute names

df.columns=['a','b','c','d','e']
df.head(2)
df.columns = ['CountryName','CountryCode','BirthRate','InternetUsers','IncomeGroup']
df.head(2)
df['mycalc'] = df.BirthRate * df.InternetUsers
df
df.drop('mycalc',axis = 1)
df.head(1)
#internet users less than 2
df[df['InternetUsers'] < 2]
df[df['BirthRate'] > 40] # brithrate > 40
df[('BirthRate' > 40)  ('InternetUsers' < 2) ]
df['IncomeGroup'].nunique()

# matplot lib

import matplotlib.pyplot as plt
import seaborn as sns

%matplotlib inline
plt.rcParams['figure.figsize'] = 6,1
import warnings 
warnings.filterwarnings('ignore')

visi = sns.displot(df["InternetUsers"])
plt.show()

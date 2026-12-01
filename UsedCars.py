#!/usr/bin/env python
# coding: utf-8

# In[2]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_style("whitegrid")


# df=pd.read_csv("C:\\Users\\Dell\\Downloads\\CAR DETAILS FROM CAR DEKHO.csv")
# print(df)

# In[27]:


nRowsRead = 1000 
df1 = pd.read_csv("C:\\Users\\Dell\\Downloads\\CAR DETAILS FROM CAR DEKHO.csv")
df1.dataframeName = 'car data.csv'
nRow, nCol = df1.shape
print(f'There are {nRow} rows and {nCol} columns')


# In[5]:


df.shape


# In[7]:


df.head()


# In[9]:


df.info()


# In[11]:


df.describe()


# In[13]:


df.isnull().sum()


# In[15]:


sns.histplot(df["year"])


# In[18]:


sns.countplot(x=df["fuel"])


# In[25]:


sns.boxplot(x="km_driven",y="selling_price",data=df)


# In[29]:


plt.figure(figsize=(9,5))
sns.histplot(df["selling_price"],bins=40)
plt.title("Used car selling price")
plt.xlabel("selling price ")
plt.ylabel("number of cars")
plt.show()


# In[31]:


df2=pd.read_csv("C:\\Users\\Dell\\Downloads\\Car details v3.csv")
print(df2)


# In[32]:


df3=pd.read_csv("C:\\Users\\Dell\\Downloads\\car details v4.csv")
print(df3)


# In[33]:


df4=pd.read_csv("C:\\Users\Dell\\Downloads\\car data.csv")
print(df4)


# In[ ]:


numeric_coloumns=[
    "selling_price",
    "year",
    "km_driven",
    "milage",
    "engine",
    "max_power",
    "seats",
    "year"
]


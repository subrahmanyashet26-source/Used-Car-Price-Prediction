#!/usr/bin/env python
# coding: utf-8

# ## Step1-Understand the problem
# | Question | Answer |
# |---|---|
# |Target| **SellingPrice** -resale price of a used car(Indian Rupees)|
# |Task|**Regression** -The answer is a numerical value|
# |Feature|brand,year,fuel,km_driven,transmission|
# |Message|**MAE**(average prediction error), **RMSE** and **R²** score|
# |User|Used car buyers,sellers,and dealers who want to estimate fair resale prices|

# # Step2-Import the Librries

# In[3]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
sns.set_style("whitegrid")


# # Step3-Load the data set

# In[4]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\Car details v3.csv")
df.head()


# # Step4-Explore the Dataset

# In[5]:


df.info()
print("\n Missing values:\n",df.isnull().sum())
print("\nDuplication Rows:",df.duplicated().sum())
df.describe()


# In[6]:


plt.figure(figsize=(8,5))
plt.hist(df["selling_price"],bins=30)
plt.title("Distribution of used car price")
plt.xlabel("Selling Price")
plt.ylabel("Frequency")
plt.show()


# In[7]:


plt.figure(figsize=(8,5))
plt.boxplot(x=df["selling_price"])
plt.title("Boxplot of selling price")
plt.xlabel("Selling Price")
plt.show()


# In[8]:


plt.figure(figsize=(8,5))
plt.scatter(df["year"],df["selling_price"])
plt.title("Scatter Plot of Year vs selling price")
plt.xlabel("Manufactering Year")
plt.ylabel("Selling Price")
plt.show()


# In[10]:


plt.figure(figsize=(8,5))
numeric_df=df.select_dtypes(include=["number"])
sns.heatmap(numeric_df.corr(),annot=True,cmap="coolwarm")
plt.title("Correlation ")
plt.show()


# # Step5-Clean the data

# In[11]:


df=df.drop_duplicates()
print(df.shape)


# # Step6-Turn text columns into numbers(one-hot encoding)

# In[12]:


df_encoded=pd.get_dummies(df,drop_first=True,dtype=int)
df_encoded.head()


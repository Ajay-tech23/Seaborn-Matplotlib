#!/usr/bin/env python
# coding: utf-8

# We use distribution plots to visualize the distribution of quantitative data.
# 
# Let's discuss some plots that allow us to visualize the distribution of a data set. These plots are:
# 
# distplot/histplot
# jointplot
# pairplot
# rugplot

# In[2]:


import matplotlib.pyplot as plt
import seaborn as sns


# In[4]:


df=sns.load_dataset('tips')
df


# In[6]:


df['size'].unique()


# 1- DISTRIBUTION PLOT(DISPLOT) AND HISTOGRAM PLOT(HISTPLOT) ARE SAME

# In[13]:


#sns.displot(df['total_bill'],bins=100)
sns.histplot(df['total_bill'],bins=20,kde=True)


# In[16]:


# TWO HISTOGRAM PLOT WITH TWO PROPERTY
plt.subplot(1,2,1)
sns.histplot(df['total_bill'],bins=20,kde=True)
plt.subplot(1,2,2)
sns.histplot(df['tip'],bins=20,kde=True)


# 2 - JOINPLOT 

# That are used two join two value and compare it

# In[17]:


sns.jointplot(x='total_bill',y='tip',data=df,kind='scatter')


# In[18]:


sns.jointplot(x='total_bill',y='tip',data=df,kind='kde')


# In[19]:


sns.jointplot(x='total_bill',y='tip',data=df,kind='hex')


# In[20]:


sns.jointplot(x='total_bill',y='tip',data=df,kind='reg')


# 3- PAIR PLOT

# In[21]:


sns.pairplot(df)


# In[23]:


sns.pairplot(df,hue='sex',palette='rainbow')


# In[24]:


sns.pairplot(df,hue='size',palette='rainbow')


# 4 - RUGPLOT

# In[25]:


sns.rugplot(df['total_bill'])


# In[ ]:





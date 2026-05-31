#!/usr/bin/env python
# coding: utf-8

# lmplot()
# regression plot is used in machine learning so we will not fully discuss what, how and where it is used but we will see how it is created and what are the values we can put inside it
# 
# 

# In[5]:


import seaborn as sns
import matplotlib.pyplot as plt 


# In[7]:


tips = sns.load_dataset("tips")
tips


# In[10]:


sns.lmplot(x = 'total_bill',y = 'tip',data = tips)


# In[11]:


sns.lmplot(x = 'total_bill',y = 'tip',data = tips,hue = 'sex')


# In[12]:


sns.lmplot(x = 'total_bill',y = 'tip',data = tips,hue = 'sex',palette="coolwarm")


# In[13]:


sns.lmplot(x = 'total_bill',y = 'tip',data = tips,hue = 'sex',markers=['o','v'],palette="coolwarm")


# In[ ]:





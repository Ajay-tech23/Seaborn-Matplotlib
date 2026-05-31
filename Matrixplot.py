#!/usr/bin/env python
# coding: utf-8

# In[8]:


import seaborn as sns
import matplotlib.pyplot as plt


# In[9]:


flights=sns.load_dataset('flights')
flights


# In[10]:


tips=sns.load_dataset('tips')
tips


# HEAP MAP

# In[15]:


tipscorr = tips[['total_bill','tip','size']]
tipscorr


# In[16]:


tipscorr.corr()


# In[18]:


sns.heatmap(tipscorr.corr(),annot=True)


# CLUSTER MAP

# In[19]:


sns.clustermap(tipscorr.corr(),annot=True)


# PIVOT TABLE HEAT MAP

# In[20]:


pvtflight=flights.pivot_table(values='passengers',index='month',columns='year')


# In[21]:


pvtflight


# In[22]:


sns.heatmap(pvtflight)


# In[ ]:





#!/usr/bin/env python
# coding: utf-8

# In[23]:


get_ipython().system('pip install plotly')
get_ipython().system('pip install cufflinks')


# In[31]:


import seaborn as sns
import pandas as pd 
import cufflinks as cf 
from plotly.offline import iplot


# In[32]:


tips = sns.load_dataset('tips')
tips


# In[33]:


#tips['total_bill'].iplot()


# In[34]:


#tips.groupby('day')['tip'].mean().iplot(kind='bar')


# In[35]:


#tips.iplot(kind='scatter',x ='total_bill',y = 'tip',mode = 'markers')


# In[37]:


#tips[['total_bill','day']].iplot(kind = 'box',x = 'total_bill',y = 'day')


# In[ ]:





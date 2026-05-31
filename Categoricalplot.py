#!/usr/bin/env python
# coding: utf-8

# Categorical Data Plots
# Now let's discuss using seaborn to plot categorical data! There are a few main plot types for this:
# 
# boxplot
# violinplot
# stripplot
# swarmplot
# barplot
# countplot
# Let's go through examples of each!

# In[1]:


import seaborn as sns
import matplotlib.pyplot as plt


# In[2]:


df=sns.load_dataset('tips')
df


# 1- COUNTPLOT

# In[5]:


sns.countplot(x=df['sex'],hue=df['smoker'])


# In[6]:


sns.countplot(x=df['day'])


# 2 - BAR PLOT

# In[8]:


sns.barplot(x=df['sex'],y=df['total_bill'])


# You can change the estimator object to your own function, that converts a vector to a scalar Mean (default): np.mean Median: np.median Sum: np.sum Count: len (to count the number of observations) Standard Deviation: np.std Minimum: np.min Maximum: np.max

# In[10]:


import numpy as np
sns.barplot(x=df["sex"],y=df["total_bill"],estimator=np.sum)


# In[12]:


import numpy as np
sns.barplot(x=df["sex"],y=df["tip"],estimator=np.sum)


# 3- BOX PLOT IS VERY USEFULL

# In[24]:


sns.boxplot(x='tip',y='day',data=df,palette='rainbow')


# boxplot and violinplot
# boxplots and violinplots are used to shown the distribution of categorical data. A box plot (or box-and-whisker plot) shows the distribution of quantitative data in a way that facilitates comparisons between variables or across levels of a categorical variable. The box shows the quartiles of the dataset while the whiskers extend to show the rest of the distribution, except for points that are determined to be “outliers” using a method that is a function of the inter-quartile range.

# 4- VIOLINPLOT

# In[18]:


sns.violinplot(x='day',y='total_bill',data=df)


# stripplot and swarmplot
# The stripplot will draw a scatterplot where one variable is categorical. A strip plot can be drawn on its own, but it is also a good complement to a box or violin plot in cases where you want to show all observations along with some representation of the underlying distribution.
# 
# The swarmplot is similar to stripplot(), but the points are adjusted (only along the categorical axis) so that they don’t overlap. This gives a better representation of the distribution of values, although it does not scale as well to large numbers of observations (both in terms of the ability to show all the points and in terms of the computation needed to arrange them).

# 5 - STRIPPLOT

# In[19]:


sns.stripplot(x='day',y='total_bill',data=df)


# 6 - SWARMPLOT

# In[20]:


sns.swarmplot(x='day',y='total_bill',data=df)


# COMBINE VIOLIPORT AND SWARMPLOT

# In[23]:


sns.violinplot(x='tip',y="day" , data=df)
sns.swarmplot(x='tip',y="day" , data=df)


# In[ ]:





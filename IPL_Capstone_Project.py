#!/usr/bin/env python
# coding: utf-8

# In[7]:


import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")
df=pd.read_csv(r'IPL.csv')
df


# In[8]:


df.info()


# In[9]:


df.isnull().sum()


# Which team won the most matches?

# In[10]:


match_wins=df["match_winner"].value_counts()
sns.barplot(y=match_wins.index,x=match_wins.values,palette='viridis')
plt.title("Most match win by team")


# Toss Decision Trends
# 

# In[11]:


sns.countplot(x=df["toss_decision"],palette="rainbow")


# Toss Winner vs Match Winner

# In[19]:


count = df[df['toss_winner'] == df['match_winner']]['match_id'].count()
percentage = (count *100)/df.shape[0]
percentage.round(2)


# How do teams win? (Runs vs Wickets)

# In[20]:


sns.countplot(x = df['won_by'])
plt.title("Won by")


# 1 Most "Player of the Match" Awards

# In[24]:


count1=df["player_of_the_match"].value_counts().head(10)


# In[25]:


sns.barplot(x=count1.values,y=count1.index,palette="mako")
plt.title("Man of the match award")


# 2 Top Scorers

# In[31]:


high=df.groupby("top_scorer")['highscore'].sum().sort_values(ascending=False).head(2)
high


# In[34]:


high.plot(kind='barh')


# 10 Best Bowling Figures

# In[33]:


df['highest_wickets'] = df['best_bowling_figure'].apply(lambda x :x.split('--')[0])
df['highest_wickets'] = df['highest_wickets'].astype(int)
top_bowlers = df.groupby('best_bowling')['highest_wickets'].sum().sort_values(ascending=False).head(10)
top_bowlers.plot(kind = 'barh')


# Venue Analysis
# Most Matches Played by Venue

# In[37]:


mostmatch=df["venue"].value_counts()
sna.barplot(x=mostmatch.values,y=mostmatch.index,palette="dark")


# : Who won the highest margin by runs?

# In[38]:


df[df['won_by'] == 'Runs'].sort_values(by = 'margin',ascending=False).head(1)[['match_winner','margin']]


# : Which player had the highest individual score

# In[40]:


df[df['highscore'] == df['highscore'].max()][['top_scorer','highscore']]


# In[ ]:





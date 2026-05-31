#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# MATPLOTLIB BASIC

# In[4]:


x=np.linspace(0,5,11)
x
y=x**2
y


# In[6]:


plt.plot(x,y)
plt.title("Graph")
plt.xlabel("Ajay")
plt.ylabel("janki")


# SUBPLOTS IN MATPLOTLIB

# In[12]:


plt.subplot(2,2,1)
plt.subplot(2,2,2)
plt.plot(x**2,x**2)
plt.subplot(2,2,4)
plt.plot(x,y)
plt.subplot(2,2,3)
plt.plot(y,x)



# In[ ]:


OBJECT ORIENTED WAY


# Matplotlib allows the aspect ratio, DPI and figure size to be specified when the Figure object is created. You can use the figsize and dpi keyword arguments.
# 
# figsize is a tuple of the width and height of the figure in inches dpi is the dots-per-inch (pixel per inch).

# In[24]:


fig=plt.figure(figsize=(10,8),dpi=100)
axis1=fig.add_axes([0.1,0.1,1,1])
# left button width height
axis1.plot(x,y)
axis2=fig.add_axes([0.3,0.4,0.3,0.3])
axis2.plot(x,y)


# TYPES OF PLOT

# In[25]:


plt.scatter(x,y)


# In[26]:


from random import sample
data = sample(range(1,1000),100)
plt.hist(data)


# In[27]:


plt.boxplot(x)


# SAVING PLOT

# In[29]:


fig=plt.figure()
ax=fig.add_axes([0.1,0.1,0.8,0.8])
ax.plot(x,y)
plt.savefig("basicplot.png")


# WORKING WITH IMAGES

# Matplotlib working with image but seaborn not

# In[30]:


import matplotlib.image as mping


# In[33]:


img=mping.imread('images.jpeg')
plt.imshow(img)
plt.axis('off')


# In[34]:


cropped_img = img[50:200, 100:300]  # crop: rows 50-200, cols 100-300
plt.imshow(cropped_img)
plt.axis('off')


# OPTIONAL DESIGING

# In[36]:


plt.plot(x,y,color="pink")


# In[37]:


xaxis = np.linspace(0,5,11)


# In[38]:


fig, ax = plt.subplots(figsize=(12,6))

ax.plot(xaxis, xaxis+1, color="red", linewidth=0.25)
ax.plot(xaxis, xaxis+2, color="red", linewidth=0.50)
ax.plot(xaxis, xaxis+3, color="red", linewidth=1.00)
ax.plot(xaxis, xaxis+4, color="red", linewidth=2.00)

# possible linestype options ‘-‘, ‘–’, ‘-.’, ‘:’, ‘steps’
ax.plot(xaxis, xaxis+5, color="green", lw=3, linestyle='-')
ax.plot(xaxis, xaxis+6, color="green", lw=3, ls='-.')
ax.plot(xaxis, xaxis+7, color="green", lw=3, ls=':')

# custom dash
line, = ax.plot(xaxis, xaxis+8, color="black", lw=1.50)
line.set_dashes([5, 50, 15, 50]) # format: line length, space length, ...

# possible marker symbols: marker = '+', 'o', '*', 's', ',', '.', '1', '2', '3', '4', ...
ax.plot(xaxis, xaxis+ 9, color="blue", lw=3, ls='-', marker='+')
ax.plot(xaxis, xaxis+10, color="blue", lw=3, ls='--', marker='o')
ax.plot(xaxis, xaxis+11, color="blue", lw=3, ls='-', marker='s')
ax.plot(xaxis, xaxis+12, color="blue", lw=3, ls='--', marker='1')
ax.plot(xaxis, xaxis+13, color="purple", lw=1, ls='-', marker='o', markersize=2)
ax.plot(xaxis, xaxis+14, color="purple", lw=1, ls='-', marker='o', markersize=4)
ax.plot(xaxis, xaxis+15, color="purple", lw=1, ls='-', marker='o', markersize=8, markerfacecolor="red")
ax.plot(xaxis, xaxis+16, color="purple", lw=1, ls='-', marker='s', markersize=8, 
        markerfacecolor="yellow", markeredgewidth=3, markeredgecolor="green");


# In[ ]:





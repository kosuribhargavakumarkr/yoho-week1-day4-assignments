#!/usr/bin/env python
# coding: utf-8

# # Day 4 - Python Practice
# 
# ## Jupyter Notebook Learning
# 
# This notebook contains my Python practice exercises.

# In[1]:


employees = ["Arun", "Priya", "Rahul", "Divya"]

for employee in employees:
    print("Employee name:", employee)


# In[2]:


get_ipython().run_line_magic('timeit', '[x * 2 for x in range(1000)]')


# In[3]:


get_ipython().run_cell_magic('timeit', '', '\nresult = []\n\nfor x in range(1000):\n    result.append(x * 2)\n')


# ## Performance Comparison
# 
# 1. List comprehension took 45.1 microseconds.
# 2. Normal for loop took 55.6 microseconds.
# 3. List comprehension was faster in this test.
# 4. %timeit helps measure and compare Python execution time.

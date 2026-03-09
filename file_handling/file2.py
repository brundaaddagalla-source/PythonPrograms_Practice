#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as figfac
import base64
from datetime import datetime,date,timedelta
import json

from pandas.api.types import is_numeric_dtype
from pandas.api.types import is_string_dtype
from pandas.api.types import is_object_dtype
from pandas.api.types import is_categorical_dtype
import scipy
from scipy import stats
import math
import lifelines
from lifelines import KaplanMeierFitter
from lifelines.utils import median_survival_times
from lifelines.statistics import pairwise_logrank_test
from lifelines import CoxPHFitter
from lifelines.statistics import proportional_hazard_test

import statsmodels.api as sm
import statsmodels.formula.api as smf
from matplotlib import pyplot as plt

from scipy.stats import chi2_contingency


import seaborn as sns
import re
import random
import nbformat
import datetime


import plotly.io as pio
pio.renderers.default = 'iframe'
import warnings
warnings.filterwarnings('ignore')


# In[ ]:


def get_coxmodel_result(df_in,ttevariable,eventvariable):
    """
    Function to plot distribution of Event using Plotly GO    
    Args
        df_in (dataframe) : pandas data frame , name of the database to read from
        ttevariable (str) : string , name of column in df_in which contain Time-To-Event data in (days or in years)
        eventvariable (str) : string , name of column in df_in which contain Event data in (binary viable 1-event(death),0-survival)   
    Return:
          df_out : pandas data frame 
    """
    df = df_in.copy()
    cph0 = CoxPHFitter(alpha=0.05,penalizer=0.1)
    cph0.fit(df, duration_col = ttevariable , event_col = eventvariable,show_progress=False)
    tdf_model0 = cph0.summary
    obs_count0 = cph0._n_examples
    number_of_events0 = cph0.event_observed.sum()
    df_out = tdf_model0.loc[:,['exp(coef)', 'exp(coef) lower 95%', 'exp(coef) upper 95%', 'p','-log2(p)']].copy()
    df_out["number_of_observations"] = obs_count0
    df_out["number_of_events_observed"] = number_of_events0
    #df_out = df_out.reset_index()
    df_out['Variables'] = df_out.index
    
    return(df_out)


# In[ ]:





# In[ ]:


chi_df1 = pd.DataFrame([[841,436],
                       [1751,721]],
                     columns=["lessthan65group","greaterthan150"],
                     index=["MACE","NonMace"])
chi_df2 = pd.DataFrame([[210,102],
                       [2382,1055]],
                     columns=["lessthan65group","greaterthan150"],
                     index=["IS","NonIS"])
chi_df3 = pd.DataFrame([[195,93],
                       [2397,1064]],
                     columns=["lessthan65group","greaterthan150"],
                     index=["death","Nondeath"])


# In[ ]:


for df,cohortname in zip([chi_df1,chi_df2,chi_df3],["Mace v NonMace","IS Vs NonIS","dath Vs NonDeath"]):
    stat, p, dof, expected = chi2_contingency(df)
    print(df)
    print("{} p value is {}".format(cohortname,str(p)))
    alpha = 0.05
    if p <= alpha:
        print('P-value is significant')
    else:
        print('P-value is Non-significant')
    print("....................................................................................................................")


# In[ ]:


df_in = pd.read_csv('orgd1.csv')
df_in.rename(columns={'var1':'lpa','var2':'age','var3':'gender','var4':'sbp','var5':'ldlc','var6':'smoking','var7':'tte','var8':'target'},inplace=True)

import warnings
warnings.filterwarnings('ignore')

# In[ ]:


df_in.head()


# In[ ]:


model_df1 = df_in.copy()


# In[ ]:


model_df1.head(2)


# In[ ]:


model_df1["gender"].unique()


# In[ ]:


model_df1["smoking"].unique()


# In[ ]:


model_df1['gender_Male'] = np.where((model_df1['gender']=="Male") ,1,0)
model_df1['current_smoker'] = np.where((model_df1['smoking']=="1_current smoker") ,1,0)
model_df1['previously_smoked'] = np.where((model_df1['smoking']=="2_previously smoked") ,1,0)
model_df1['never_smoked'] = np.where((model_df1['smoking']=="3_never smoked") ,1,0)


# In[ ]:


model_df1.head()


# In[ ]:


model_df1 = model_df1.drop("smoking", axis = 1)
model_df1 = model_df1.drop("gender", axis = 1) 


# In[ ]:


model_df1.head()


# In[ ]:


model_df1["lpa_group"] = np.where((model_df1['lpa'] < 65) ,0,np.where((model_df1['lpa']>=65) & (model_df1['lpa']<=10000) ,1,None))
# model_df1["lpa_group"] = np.where((model_df1['lpa'] < 65) ,0,np.where((model_df1['lpa']>=105) & (model_df1['lpa']<=10000) ,1,None))
# model_df1["lpa_group"] = np.where((model_df1['lpa'] < 65) ,0,np.where((model_df1['lpa']>=150) & (model_df1['lpa']<=10000) ,1,None))
# model_df1["lpa_group"] = np.where((model_df1['lpa'] < 65) ,0,np.where((model_df1['lpa']>=190) & (model_df1['lpa']<=10000) ,1,None))


# In[ ]:


model_df1.head(2)


# In[ ]:


model_df1 = model_df1.drop("lpa", axis = 1)  


# In[ ]:


model_df1.head(2)


# In[ ]:


eventvariable="target"
ttevariable = "tte"
df = model_df1.copy()
df = df.loc[df.notna().all(axis='columns')]

cph0 = CoxPHFitter(alpha=0.05,penalizer=0.1)
cph0.fit(df, duration_col = ttevariable , event_col = eventvariable,show_progress=True)
tdf_model0 = cph0.summary
obs_count0 = cph0._n_examples


# In[ ]:


tdf_model0


# In[ ]:


obs_count0


# In[ ]:


model_df1.shape


# In[ ]:


cph0.print_summary()


# In[ ]:





# In[ ]:


def missing_values_table(df):
    mis_val = df.isnull().sum()
    mis_val_percent = 100 * df.isnull().sum() / len(df)
    mis_val_table = pd.concat([mis_val, mis_val_percent], axis=1)
    mis_val_table_ren_columns = mis_val_table.rename(
    columns = {0 : 'Missing Values', 1 : '% of Total Values'})
    mis_val_table_ren_columns = mis_val_table_ren_columns[
        mis_val_table_ren_columns.iloc[:,1] != 0].sort_values(
    '% of Total Values', ascending=False).round(1)
    print ("Your selected dataframe has " + str(df.shape[1]) + " columns.\n"      
        "There are " + str(mis_val_table_ren_columns.shape[0]) +
            " columns that have missing values.")
    return mis_val_table_ren_columns


# In[ ]:


missing_values_table(df=model_df1)


# In[ ]:


mean_ldlc = model_df1['ldlc'].mean()
model_df1['ldlc'].fillna(mean_ldlc, inplace=True)
mean_sbp = model_df1['sbp'].mean()
model_df1['sbp'].fillna(mean_sbp, inplace=True)


# In[ ]:


missing_values_table(df=model_df1)


# In[ ]:


eventvariable="target"
ttevariable = "tte"
df = model_df1.copy()
df = df.loc[df.notna().all(axis='columns')]

cph1 = CoxPHFitter(alpha=0.05,penalizer=0.1)
cph1.fit(df, duration_col = ttevariable , event_col = eventvariable,show_progress=True)
tdf_model1 = cph1.summary
obs_count1 = cph1._n_examples


# In[ ]:


cph0.print_summary()


# In[ ]:


obs_count1


# In[ ]:





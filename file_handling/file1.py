import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import re
import random
import plotly.figure_factory as figfac
import nbformat

import plotly.graph_objects as go 
import plotly.express as px
import datetime
from pandas.api.types import is_numeric_dtype
from pandas.api.types import is_string_dtype
from pandas.api.types import is_object_dtype
from pandas.api.types import is_categorical_dtype
from scipy import stats
from scipy.stats import skew
from scipy.stats import beta, norm
import math



import plotly.io as pio
pio.renderers.default = 'iframe'


# In[ ]:


import lifelines
from lifelines import KaplanMeierFitter
from lifelines.utils import median_survival_times
from lifelines.statistics import pairwise_logrank_test
from lifelines import CoxPHFitter
from lifelines.statistics import proportional_hazard_test
from lifelines.plotting import add_at_risk_counts

import statsmodels.api as sm
import statsmodels.formula.api as smf
from matplotlib import pyplot as plt


# In[ ]:


import warnings
warnings.filterwarnings('ignore')

import matplotlib.pyplot as plt




# In[ ]:


# 5th Percentile
def q05(x):
    return np.round(x.quantile(0.05),2)

# 10th Percentile
def q10(x):
    return np.round(x.quantile(0.1),2)

# 50th Percentile
def q50(x):
    return np.round(x.quantile(0.5),2)

# 90th Percentile
def q90(x):
    return np.round(x.quantile(0.9),2)
# 95th Percentile
def q95(x):
    return np.round(x.quantile(0.95),2)

def q96(x):
    return np.round(x.quantile(0.96),2)

def q97(x):
    return np.round(x.quantile(0.97),2)

def q98(x):
    return np.round(x.quantile(0.98),2)

def q99(x):
    return np.round(x.quantile(0.99),2)

def pat_unique_count(x):
    return len(x.unique())

def round_mean(x):
    return np.round(x.mean(), 2)

def round_median(x):
    return np.round(x.median(), 2)

def round_std(x):
    return np.round(x.std(), 2)

def get_iqr(x):
    return (np.round(x.quantile(0.75),2) - np.round(x.quantile(0.25),2))


def get_cuberoot(x):
    if 0<=x: return (x**(1./3.))
    return -(-x)**(1./3.)
def get_roundup(x):
    return math.ceil(x)


# In[ ]:


def rep_descriptive_stat_numericvar(df_in,var):
    """ This function finds descriptive statistics for a pandas dataframe and a particular variable
    Args
        df_in: pandas data frame , name of the database to read from
        var: string , name of columns in df which descriptive statitiscs required
    Returns
        sstat: pandas dataframe contain descriptive statistics
    """
    #print("variablename is ........",var)
    df_in1 = df_in.copy()    
    perc =[.25,.50,.75]
    
    sstat = df_in1[var].describe(percentiles = perc)
    ncount = df_in1[var].shape[0]
    r1val="{} ({})".format(np.round(sstat["mean"],2),np.round(sstat["std"],2))
    r2val="{} ({})".format(np.round(sstat["50%"],2),np.round(sstat["75%"]-sstat["25%"],2))
    r3val="{}, {}".format(np.round(sstat["min"],2),np.round(sstat["max"],2))
    missingc = ncount-sstat["count"]
    r4val="{}, {}".format(np.round(sstat["count"],0),np.round(missingc,0))
    
    # list of columns
    varname = [var,var,var,var]
    statname = ["Mean (SD)", "Median (IQR)", "Min, Max","#n, missing"]
    statval = [r1val, r2val, r3val,r4val]

    # dictionary of lists 
    statdict = {'variable_name':varname,'description': statname, 'stats': statval} 
    stat_df = pd.DataFrame(statdict)
    
    #np.round(x.mean(), 0)
    
    return stat_df


# In[ ]:


def rep_descriptive_stat_numericvar_expand(df_in,var):
    """ This function finds descriptive statistics for a pandas dataframe and a particular variable
    Args
        df_in: pandas data frame , name of the database to read from
        var: string , name of columns in df which descriptive statitiscs required
    Returns
        sstat: pandas dataframe contain descriptive statistics
    """
    df_in1 = df_in.copy()    
    perc =[.25,.50,.75]
    
    sstat = df_in1[var].describe(percentiles = perc)
    r1val="{} ({})".format(np.round(sstat["mean"],2),np.round(sstat["std"],2))
    r2val="{} ({})".format(np.round(sstat["50%"],2),np.round(sstat["75%"]-sstat["25%"],2))
    r3val="{}, {}".format(np.round(sstat["min"],2),np.round(sstat["max"],2))
    
    val1 = np.round((df_in1[var].shape[0]-sstat["count"]),0)
    val2 = np.round(sstat["count"],0)
    val3 = np.round(sstat["mean"],2)
    val4 = np.round(sstat["std"],2)
    val5 = np.round(sstat["min"],2)
    val6 = np.round(sstat["25%"],2)
    val7 = np.round(sstat["50%"],2)
    val8 = np.round(sstat["75%"],2)
    val9 = np.round(sstat["max"],2)
    
    # list of columns
    varname = [var,var,var,var,var,var,var,var,var]
    statname = ["missing","count","mean","std","Min","25%","50%","75%","Max"]
    statval = [val1, val2, val3,val4,val5,val6,val7,val8,val9]
    


    # dictionary of lists 
    statdict = {'variable_name':varname,'description': statname, 'stats': statval} 
    stat_df = pd.DataFrame(statdict)
    
    #np.round(x.mean(), 0)
    
    return stat_df


# In[ ]:


def rep_descriptive_stat_groupvar(df_in,var):
    """ This function finds descriptive statistics for a pandas dataframe and a particular variable
    Args
        df_in: pandas data frame , name of the database to read from
        var: string , name of columns in df which descriptive statitiscs required
    Returns
        sstat: pandas dataframe contain descriptive statistics
    """
    df_in1 = df_in.copy()    
    dlist=[]
    for i,j,k in zip(df_in1.groupby(var).size().index,(df_in1.groupby(var).size()),(df_in1.groupby(var).size()*100/df_in1.shape[0])):
        r3val="{}, ({})".format(np.round(j,2),np.round(k,2))
        dlist.append([i,j,k,r3val])            
    stat_df=pd.DataFrame(dlist,columns=["Group_name","Group_count","Group_percent","stats"])
    stat_df.loc[stat_df['Group_name'] == '',["Group_name"]]="Missing/Unknown" 
    stat_df["variable_name"]=var
    stat_df["description"]=stat_df['Group_name']   
    stat_df = stat_df[["variable_name","description","stats"]]   
    
    return stat_df


# In[ ]:


def get_descriptive_statitic(df_in,var):
    """ This function finds descriptive statistics for a pandas dataframe and a particular variable
    Args
        df_in: pandas data frame , name of the database to read from
        var: string , name of columns in df which descriptive statitiscs required
    Returns
        sstat: pandas dataframe contain descriptive statistics
    """
    df_in1 = df_in.copy()
    #import is_string_dtype,is_numeric_dtype,is_object_dtype,is_categorical_dtype from pandas.api.types
    perc =[.01,.05,0.1,.20,.25,.40,.50,.60,.75,.80,.95,.96,.97,.98,.99] 
    #perc =[.25,.50,.75]
    include=['object', 'float', 'int']
    a="no"
    if is_numeric_dtype(df_in1[var]) or is_categorical_dtype(df_in1[var]) or is_string_dtype(df_in1[var]) or is_object_dtype(df_in1[var]):a="yes"    
    if a=="no":
        print(var," is non numeric or categogical ,supply numeric or categorical variables only")
        return
    if df_in1[var].count()==df_in1[var].nunique():
        pass
        #print(var," is a ID variable")
        #return  
    else:
        if is_numeric_dtype(df_in1[var]) and (df_in1[var].nunique()<4):
            df_in1[var] = df_in1[var].astype(dtype='category', copy=None, errors='ignore')
        else:pass
        
    if is_numeric_dtype(df_in1[var]):
        sstat = df_in1[var].describe(percentiles = perc)
        #sstat = df_in1[var].describe(percentiles = perc, include = include)        
        c=round((sstat["count"]*100/df_in1.shape[0]),2)
        s1=pd.Series(c,index=["percent"])
        var1=np.round(np.var(df_in1[var]),2)
        s2=pd.Series(var1,index=["Variance"])
        skew1=np.round(stats.skew(df_in1[var],nan_policy="omit"),2)
        s3=pd.Series(skew1,index=["Skewness"])
        kurt1=np.round(stats.kurtosis(df_in1[var],nan_policy="omit"),2)
        s4=pd.Series(kurt1,index=["Kurtosis"])  
        upper_CI=   np.round( (np.mean(df_in1[var])  + (1.96 *  np.std(df_in1[var]) / np.sqrt(df_in1.shape[0]-1))) ,2) 
        lower_CI=   np.round( (np.mean(df_in1[var])  - (1.96 *  np.std(df_in1[var]) / np.sqrt(df_in1.shape[0]-1))) ,2) 
        s5=pd.Series(upper_CI,index=["mean_upper_CI"]) 
        s6=pd.Series(lower_CI,index=["mean_lower_CI"])
        
        
        sstat = pd.concat([sstat,s1])                              # use concat method,append method is depricated
        sstat = pd.concat([sstat,s2])
        sstat = pd.concat([sstat,s3])                             # use concat method,append method is depricated
        sstat = pd.concat([sstat,s4])
        sstat = pd.concat([sstat,s5])                            # use concat method,append method is depricated
        sstat = pd.concat([sstat,s6])
        
        #sstat=sstat.append(s1)                              # use concat method,append method is depricated
        #sstat=sstat.append(s2)
        #sstat=sstat.append(s3)                              # use concat method,append method is depricated
        #sstat=sstat.append(s4)
        #sstat=sstat.append(s5)                              # use concat method,append method is depricated
        #sstat=sstat.append(s6)
        dcv=[]   # for coefficient of variance
        for i in sstat.index:
            if i in ["25%","50%","75%","95%"]:
                j=i+" CV"
                tdf1=df_in1.loc[df_in1[var]<=sstat[i]]    # this line needs to check if it is working fine or not
                cv_val=round((np.std(tdf1[var]) / np.mean(tdf1[var])),2)
                dcv.append([j,cv_val])        
        dlist=[]
        for i,j in zip(sstat.index,sstat):
            if (i == "mean") or (i =="std"):
                dlist.append([i,round(j,2)]) 
            else:
                dlist.append([i,j]) 

        for k in dcv:
            dlist.append(k)
        sstat=pd.DataFrame(dlist,columns=["Statistics",var])  #+"Statistics_Value"
    if is_categorical_dtype(df_in1[var]) or is_string_dtype(df_in1[var]) or is_object_dtype(df_in1[var]):
        dlist=[]
        for i,j,k in zip(df_in1.groupby(var).size().index,(df_in1.groupby(var).size()),round((df_in1.groupby(var).size()*100/df_in1.shape[0]),2)):
            dlist.append([i,j,k])            
        sstat=pd.DataFrame(dlist,columns=["Group_name","Group_count","Group_percent"])
        sstat.loc[sstat['Group_name'] == '',["Group_name"]]="Missing/Unknown" 
    return sstat


# In[ ]:


def get_grouped_box_go(df_in,boxvariable,groupcategoricalvariable = None):
    """
    Function to plot a bar graph with multiple bars per category using PLOTLY GRAPH OBJECTS
    Args:
       df_in (dataframe):pandas dataframe which would be used as the data to make the barplot
       boxvariable (str):name of numeric column of df_in which has names of traces to be plotted for each group (label)
       groupcategoricalvariable (str): name of categorical column based on which the box plots are to split into categories
    Return:
          figure: group / single box plot
    
    """
    df = df_in.copy()
    figure = go.Figure()
    if groupcategoricalvariable == None:
        figure.add_trace(go.Box(y=df[boxvariable],
                            marker=dict(color='rgb(8,81,156)',outliercolor='rgba(219, 64, 82, 0.6)',
                            line=dict(outliercolor='rgba(219, 64, 82, 0.6)',outlierwidth=2)),
                            line_color='rgb(8,81,156)',
                            name = boxvariable))

    if groupcategoricalvariable != None:
        for i in df[groupcategoricalvariable].unique():
            trace_names = [i for i in df[groupcategoricalvariable].unique()]            
            colornames = px.colors.qualitative.G10[:len(trace_names)]
            colordict = {k:v for k,v in zip(trace_names,colornames)}
            figure.add_trace(go.Box(name=i,y=df.loc[df[groupcategoricalvariable]==i,boxvariable],marker=dict(color=colordict[i])))
        if df_in.empty:
            figure.add_annotation(dict(font=dict(color='black',size=15),
                                            x=0.34,
                                            y=0.5,
                                            showarrow=False,
                                            text="There are no records to display",
                                            textangle=0,
                                            xanchor='left',
                                            xref="paper",
                                            yref="paper"))
            figure.update_xaxes(showgrid = False)
            figure.update_yaxes(showgrid = False)
    
    if groupcategoricalvariable == None:
        fig_title1 = "Box plot of <br> {}".format(boxvariable)
        fig_x_title1 = ""
    else:
        fig_title1 = "Box plot of {} <br> in {} group".format(boxvariable,groupcategoricalvariable)
        fig_x_title1 = "{}".format(groupcategoricalvariable)
        
           
    fig_y_title1 = "{}".format(boxvariable)    
    figure.update_traces(opacity=0.75)
    figure.update_layout(height = 450,width = 600)    
    figure['layout']['title'] = fig_title1
    figure['layout']['title_x'] = 0.5
    figure['layout']['xaxis']['title'] = fig_x_title1
    figure['layout']['yaxis']['title'] = fig_y_title1
    
    
    return(figure)


# In[ ]:


def get_kmeventditribution_plot(df_in,ttevariable,eventvariable):
    """
    Function to plot distribution of Event using Plotly GO    
    Args
        df_in (dataframe) : pandas data frame , name of the database to read from
        ttevariable (str) : string , name of column in df_in which contain Time-To-Event data in (days or in years)
        eventvariable (str) : string , name of column in df_in which contain Event data in (binary viable 1-event(death),0-survival)   
    Return:
          figure: survival plot
    """
    df = df_in.copy()            
    figure = go.Figure() 
    kmfdata = df[[ttevariable,eventvariable]]
    kmfdata = kmfdata.dropna()    
    totalN = kmfdata.shape[0]
    gdata = kmfdata.groupby([eventvariable]).size()
    gdata = gdata.sort_values(ascending=True,na_position="last")
    text1 = "Event Occured ({}%)".format(round((gdata[1]*100/totalN),2))
    text2 = "Censored ({}%)".format(round((gdata[0]*100/totalN),2))
    x = [text1,text2]
    figure.add_bar(x=x,y=[gdata[1],0],marker_color='dodgerblue',showlegend=False)
    figure.add_bar(x=x,y=[0,gdata[0]],marker_color='darkorange',showlegend=False)
    figure.update_layout(barmode="relative",xaxis_title = "", yaxis_title = "Frequency", margin = dict(r=0, t=50, l=0), font_size=14, xaxis_title_font_size=12,
                         yaxis_title_font_size = 12  ) 
    fig_title1 = "Event Distribution"       
    figure.update_traces(opacity=0.75)
    figure.update_layout(height = 450,width = 600)    
    figure['layout']['title'] = fig_title1  
    figure.update_layout( title={ 'y':0.9,'x':0.5, 'xanchor': 'center','yanchor': 'bottom'})     
    return(figure)


# In[ ]:


def get_histogram(df_in,histvar):
    """
    This Function generates a histogram plot 
    Args
        df_in: pandas data frame str, name of the database to read from
        histvar : string ,variable name for which histogram will be plotted
    Returns
        figure: histogram plot
    """    
    df = df_in.copy() 
    #df = df.dropna()
    df = df.dropna(axis=0, subset=[histvar])
    
    #fig = go.Figure(data=[go.Histogram(x=x, histnorm='probability')]) 
    fig_title1 = "Histogram of <br> {}".format(histvar)
    fig_x_title1 = "{}".format(histvar)
    datarange_min = df[histvar].min()
    datarange_max = df[histvar].max()
    dataspan = (datarange_max - datarange_min)
    dataspan10percent = dataspan*0.5 # 10% span for upeer and lower boundary of graph xrange
    xrange_min = datarange_min - dataspan10percent
    xrange_max = datarange_max + dataspan10percent
    num_observation = df[histvar].shape[0]
    sigma = np.std(df[histvar])   
    binwidth = (3.49*sigma)/get_roundup(get_cuberoot(num_observation))      #   rice's rule - 2*root3(n), Scott's normal - 3.49*sigma/root3(n), Terrell–Scott rule -root3(2n), Freedman–Diaconis rule 2*iqr(x)/root3(n)
    #binwidth = (2*get_roundup(get_cuberoot(num_observation)))
    figure = go.Figure()    
    figure.add_trace(go.Histogram(x = df[histvar], histnorm = 'probability',name = histvar,marker = dict(color ='#008000'),
                                  xbins=dict(start = datarange_min,end = datarange_max,size = binwidth)))
    figure.update_traces(opacity=0.75)
    figure.update_layout(height = 450,width = 600,xaxis_range = [xrange_min,xrange_max])    
    figure['layout']['title'] = fig_title1
    figure['layout']['title_x'] = 0.5
    figure['layout']['xaxis']['title'] = fig_x_title1
    figure['layout']['yaxis']['title'] = 'probability'
  
    
    hist_data = [df[histvar].to_list()]    
    fig2 = figfac.create_distplot(hist_data, group_labels = [histvar] , bin_size = binwidth, curve_type = 'kde') #normal
    normal_x = fig2.data[1]['x']
    normal_y = fig2.data[1]['y']
    figure.add_traces(go.Scatter(x=normal_x, y=normal_y, mode = 'lines',
                          line = dict(color='rgba(150,55,25, 160)',width = 2),name = 'kde'
                         ))    
    
    return figure


# In[ ]:


def get_scatterplot(df_in,scattervar1,scattervar2):
    """
    Function to generate 2d scatter plot
    Args:
          df_in(dataframe) : pandas dataframe which would be used as the data to make the pie-chart
          scattervar1(str) : name of variable  df_in which will use for x axis
          scattervar2(str) : name of variable  df_in which will use for y axis
    Return:
          figure: scatter plot
    """
    df = df_in.copy()    
    #colorscales = px.colors.named_colorscales()
    colorscales = ['rainbow','phase','mygbm','viridis','mrybm','plotly3', 'hsv', 'twilight','matter','thermal','speed','haline','turbo','plasma','edge', 'sunsetdark','icefire','ice', 'dense','cividis','portland','algae','electric','inferno', 'jet','magma','deep']
    colindex1 = np.random.choice(range(len(colorscales)), size=1)[0]
    recentcolor = colorscales[colindex1]
    #print(recentcolor)  
    figure = px.scatter(df, x=scattervar1,  y=scattervar2, color=scattervar2, trendline="ols",color_continuous_scale=recentcolor)  
    fig_title1 = "2D Scatter Plot of <br> {} & {}".format(scattervar1,scattervar2)  
    figure.update_traces(opacity=0.75)
    figure.update_layout(height = 450,width = 600)    
    figure['layout']['title'] = fig_title1
    figure['layout']['title_x'] = 0.5    
    return(figure)


# In[ ]:


def get_densityplot(df_in,var):
    
    fig = plt.figure()
    ax = fig.add_subplot(1,1,1)
    titlename = 'Density plot for '+ var
    df_in[var].plot.density(color='green')
    ax.title.set_text(titlename)
#     ax.set_xlabel("Time to event(in year)")
#     ax.set_ylabel("Probability or Proportion of Survival ")
    return(fig)


    


# In[ ]:


def get_correlation_heatmap(df_in):
    """
    This Function generates a correlation heatmap 
    Args
        df_in: pandas data frame str, name of the database to read from        
    Returns
        figure: Correlation plot
    """    
    df = df_in.copy()     
    fig_title1 = "Correlation Plot"    
    df_corr = df.corr().round(1)  
    # Mask to matrix
    mask = np.zeros_like(df_corr, dtype=bool)
    mask[np.triu_indices_from(mask)] = True
    # Viz
    df_corr_viz = df_corr.mask(mask)
    df_corr_viz1 = df_corr_viz.dropna(how='all').dropna(axis=1, how='all') 
    figure = px.imshow(df_corr_viz1, text_auto=True)
  
    figure.update_traces(opacity=0.75)
    figure.update_layout(height = 450,width = 600)    
    figure['layout']['title'] = fig_title1
    figure['layout']['title_x'] = 0.5     
    
    return figure


# In[ ]:


def get_pie(df_in,piecategoricalvariable):
    """
    Function to plot a pie-chart using PLOTLY GO
    arguments or parameters:
        1)Mandatory arguments-
            df (dataframe):pandas dataframe which would be used as the data to make the pie-chart
            piecategoricalvariable (str):name of categorical column of df_in whose values would be used as names/labels/categories
    Return:
          figure: pie plot
    """
    df = df_in.copy()
    tdf1 = df.groupby([piecategoricalvariable]).size()             
    figure = go.Figure()         
    figure.add_trace(go.Pie(labels=tdf1.index, values=tdf1.values,  hole = 0.1))   
    fig_title1 = "Pie Plot of <br> {}".format(piecategoricalvariable)  
    figure.update_traces(opacity=0.75,textposition='inside', textinfo='percent+label')
    figure.update_layout(height = 450,width = 600)    
    figure['layout']['title'] = fig_title1
    figure['layout']['title_x'] = 0.5    
    return(figure)


# In[ ]:


def get_KaplanMeier_plot_withRisk(df_in,ttevariable,eventvariable,titlename):
    """
    Function to plot a KaplanMeier survival plot using Plotly GO    
    Args
        df_in (dataframe) : pandas data frame , name of the database to read from
        ttevariable (str) : string , name of column in df_in which contain Time-To-Event data in (days or in years)
        eventvariable (str) : string , name of column in df_in which contain Event data in (binary viable 1-event(death),0-survival)   
    Return:
          figure: pie plot
    """
    df = df_in.loc[:,[ttevariable,eventvariable]].copy() 
    df = df.dropna() 
    #print(df.head())
    
    CI = True # True or False to show confidence intervals
    SC = False # True or False to show censor tick marks
    ciforcelines = True 
    cialpha =  0.1
    censorstyles={'ms': 5, 'marker': '|'}
    
    
    fig = plt.figure()
    ax = fig.add_subplot(1,1,1)
    kmf_ = []
    i = 0 # initialise index
  
    kmf_.append(KaplanMeierFitter())
    kmf_[i].fit(df[ttevariable], df[eventvariable], label=eventvariable)
    kmf_[i].plot_survival_function(ax=ax, ci_show=CI, show_censors=SC, censor_styles = censorstyles,ci_force_lines=ciforcelines,ci_alpha =cialpha )
    #print(kmf_[i])
    #i = i + 1 # increment index

    add_at_risk_counts(*kmf_,  ax=ax, rows_to_show=["At risk","Censored","Events"])
    ax.title.set_text(titlename)
    ax.set_xlabel("Time to event(in year)")
    ax.set_ylabel("Probability or Proportion of Survival ")
   
    return(fig)


# In[ ]:


def get_KaplanMeier_group_plot_withRisk(df_in,groupvar,ttevariable,eventvariable,titlename):
    """
    Function to plot a KaplanMeier survival plot using Plotly GO    
    Args
        df_in (dataframe) : pandas data frame , name of the database to read from
        ttevariable (str) : string , name of column in df_in which contain Time-To-Event data in (days or in years)
        eventvariable (str) : string , name of column in df_in which contain Event data in (binary viable 1-event(death),0-survival)   
        groupvar (str) : string , name of column in df_in which group survival plot needed 
    Return:
          figure:  plot
    """
    df = df_in.copy()     
    CI = False # True or False to show confidence intervals
    SC = False # True or False to show censor tick marks
    
    fig = plt.figure()
    ax = fig.add_subplot(1,1,1)
    kmf_ = []
    i = 0 # initialise index
    for name, grouped_df in df.groupby(groupvar): 
        kmf_.append(KaplanMeierFitter())
        kmf_[i].fit(grouped_df[ttevariable], grouped_df[eventvariable], label=name)
        kmf_[i].plot_survival_function(ax=ax, ci_show=CI, show_censors=SC)
        #print(kmf_[i])
        i = i + 1 # increment index

    add_at_risk_counts(*kmf_,  ax=ax, rows_to_show=["At risk","Censored","Events"])
    ax.title.set_text(titlename)
    ax.set_xlabel("Time to event(in year)")
    ax.set_ylabel("Probability or Proportion of Survival ")
    return(fig)
    
    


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


def get_information_value(data,target,prints=False):
    """
        it will get information valuefor each predictors of data dataframe 
        Arguments or parameters
           data : Pandas Dataframe contains X's(predictors) and target, no other columns            
           target : string , target variable
        Returns
           df_iv : pandas data frame contains the information value for each column        
        """ 
    iv_df = data.copy()
    #df[feature]=df[feature].fillna("NULL")
    iv_df = iv_df.fillna("NULL")
    variable_list = [i  for i in iv_df.columns if i != target]
    
    def get_iv_value(df,feature,target,prints=False):
        """
        it will get information valuefor each predictors of data dataframe 
        Arguments or parameters
           data : Pandas Dataframe contains  
           feature : string, x variable
           target : string , target variable
        Returns
           df_missing_columns : pandas data frame contains the missing data percentage in each column        
        """ 
        lst=[]
        #below are my additional codes to for bin 

        if  (df[feature].dtype!="object") & (df[feature].nunique()>70) :        
            k=round(((df[feature].nunique())/10))
            lstbins=list((df[feature].sort_values().unique()))
            bins=[]
            for x in lstbins:
                if (lstbins.index(x)%k)==0:
                    bins.append(x)
                    digitized = np.digitize(df[feature], bins)
            df["myfeature"]=pd.Series(digitized)
            for i in range(df["myfeature"].nunique()):
                val=list(df["myfeature"].unique())[i]
                lst.append([feature,val,df[df["myfeature"] == val].count()[feature],
                    df[np.logical_and((df["myfeature"]==val),(df[target]==0))].count()[feature],
                    df[(df["myfeature"]==val) & (df[target]==1)].count()[feature]
                  ])       

        else:
            #df[feature]=df[feature].fillna("NULL")
            for i in range(df[feature].nunique()):
                val=list(df[feature].unique())[i]
                lst.append([feature,val,df[df[feature] == val].count()[feature],
                    df[np.logical_and((df[feature]==val),(df[target]==0))].count()[feature],
                    df[(df[feature]==val) & (df[target]==1)].count()[feature]
                   ])
        dataiv=pd.DataFrame(lst,columns=["variable","Value","All","Good","Bad"])
        dataiv["Share"]=dataiv["All"]/dataiv["All"].sum()
        dataiv["BadRate"]=dataiv["Bad"]/dataiv["All"]
        dataiv["GoodRate"]=dataiv["Good"]/dataiv["All"]
        dataiv["distributionGood"]=dataiv["Good"]/dataiv["Good"].sum()
        dataiv["distributionBad"]=dataiv["Bad"]/dataiv["Bad"].sum()
        dataiv["WoE"]=np.log(dataiv["distributionGood"]/dataiv["distributionBad"])
        dataiv=dataiv.replace({"WoE":{np.inf:0,-np.inf:0}})
        dataiv["IV"]=dataiv["WoE"]*(dataiv["distributionGood"] - dataiv["distributionBad"])
        dataiv=dataiv.sort_values(by=["variable","Value"])
        dataiv.index=range(len(dataiv.index))
        if prints:
            print(dataiv)
            print("\n\nIV = ",dataiv["IV"].sum())
        IV_value=dataiv["IV"].sum()
        return IV_value,dataiv
    
    


    lst1=[]
    for i in variable_list:
        lst1.append([i,get_iv_value(df = iv_df, feature = i, target=target)[0]])
    lst1.sort(key=lambda x:-x[1])
    
    df_iv = pd.DataFrame(lst1,columns=["variable","IV_value"])
    df_iv.set_index("variable",drop=True,inplace=True)
    return df_iv


# In[ ]:


# df_in = pd.read_parquet('/home/pradhhi1/Testing/data/orgd1.parquet', engine='pyarrow')
df_in = pd.read_csv('orgd1.csv')
df_in.rename(columns={'var1':'lpa','var2':'age','var3':'gender','var4':'sbp','var5':'ldlc','var6':'smoking','var7':'tte','var8':'target'},inplace=True)


# In[ ]:


df_in.head(10)


# In[ ]:


df_in.info()


# In[ ]:


df_in.describe()


# In[ ]:


get_information_value(data=df_in,target="target",prints=False)


# In[ ]:


gdf1 = df_in.groupby(['target']).size().reset_index(name='counts')
gdf1["percent"] = gdf1['counts']*100/gdf1['counts'].sum()
gdf1


# In[ ]:


df_in.nunique()


# In[ ]:


missing_values_table(df=df_in)


# In[ ]:


df = df_in.drop(["tte"],axis=1)
df.info()


# In[ ]:


df.describe().T


# In[ ]:


df.describe(include="all").T


# In[ ]:


df_in.isnull().sum()


# In[ ]:


(df_in.isnull().sum()/(len(df_in)))*100


# In[ ]:


# tdf = df_in.loc[200:5237,:]
# tdf.info()
# tdf.to_csv("/home/pradhhi1/Testing/data/orgd2.csv", encoding='utf-8', index=False)
# df_in.rename(columns={'lpa_value':'lpa'}, inplace=True)
# df_in.rename(columns={'stu_age':'age','stu_SBP':'sbp','stu_LDLC':'ldlc','stu_mace_TTE':'tte','stu_target':'target'}, inplace=True)
# df_in.rename(columns={'smoke_1_current_smoker':'current_smoker','smoke_2_previously_smoked':'previously_smoked','smoke_3_never_smoked':'never_smoked'}, inplace=True)


# In[ ]:


cat_cols=df_in.select_dtypes(include=['object']).columns
num_cols = df_in.select_dtypes(include=np.number).columns.tolist()
print("Categorical Variables:")
print(cat_cols)
print("Numerical Variables:")
print(num_cols)


# In[ ]:


for col in num_cols:
    print(col)
    print('Skew :', round(df_in[col].skew(), 2))
    plt.figure(figsize = (15, 4))
    plt.subplot(1, 2, 1)
    df_in[col].hist(grid=False)
    plt.ylabel('count')
    plt.subplot(1, 2, 2)
    sns.boxplot(x=df_in[col])
    plt.show()


# In[ ]:


fig, axes = plt.subplots(1, 2, figsize = (14, 4))
# print(axes)
fig.suptitle('Bar plot for all categorical variables in the dataset')
sns.countplot(ax = axes[0], x = 'gender', data = df_in, color = 'blue', 
              order = df_in['gender'].value_counts().index);
sns.countplot(ax = axes[1], x = 'smoking', data = df_in, color = 'blue', 
              order = df_in['smoking'].value_counts().index);


# f, axs = plt.subplots(1, len(cat_cols), figsize=(10, 4))
# for ax, col in zip(axs, cat_cols):
#     sns.countplot(data=df_in, x=col,  ax=ax)
# f.tight_layout()


# In[ ]:


sns.boxplot( x="lpa", y='gender', data=df_in )
plt.show()


# In[ ]:


sns.scatterplot( x="lpa", y='smoking', data=df_in,hue='gender', size='age')
# Placing Legend outside the Figure
plt.legend(bbox_to_anchor=(1, 1), loc=2)
plt.show()


# In[ ]:


sns.pairplot(df_in, hue='gender', height=2)


# In[ ]:


fig = get_histogram(df_in=df_in,histvar="lpa")
fig.show()


# In[ ]:


fig = get_densityplot(df_in=df_in,var="lpa")


# In[ ]:


get_descriptive_statitic(df_in=df_in,var="lpa")


# In[ ]:


def log_transform(data,col):
    for colname in col:
        if (data[colname] == 1.0).all():
            data[colname + '_log'] = np.log(data[colname]+1)
        else:
            data[colname + '_log'] = np.log(data[colname])
    data.info()


# In[ ]:


log_transform(data=df_in,col=['lpa'])


# In[ ]:


sns.distplot(df_in["lpa_log"], axlabel="lpa_log")


# In[ ]:


#Bivariate Analysis
plt.figure(figsize=(13,17))
sns.pairplot(data=df_in.drop(['target','tte'],axis=1))
plt.show()


# In[ ]:


fig, axarr = plt.subplots(2, 4, figsize=(12,8))
df_in.groupby('gender')['lpa'].mean().sort_values(ascending=False).plot.bar(ax=axarr[0][0], fontsize=12)
axarr[0][0].set_title("Gender Vs LPA", fontsize=18)
df_in.groupby('gender')['age'].mean().sort_values(ascending=False).plot.bar(ax=axarr[0][1], fontsize=12)
axarr[0][1].set_title("Gender Vs Age", fontsize=18)
df_in.groupby('gender')['sbp'].mean().sort_values(ascending=False).plot.bar(ax=axarr[0][2], fontsize=12)
axarr[0][2].set_title("Gender Vs SBP", fontsize=18)
df_in.groupby('gender')['ldlc'].mean().sort_values(ascending=False).plot.bar(ax=axarr[0][3], fontsize=12)
axarr[0][3].set_title("Gender Vs LDLC", fontsize=18)


df_in.groupby('smoking')['lpa'].mean().sort_values(ascending=False).head(10).plot.bar(ax=axarr[1][0], fontsize=12)
axarr[1][0].set_title("Smoking Vs lpa", fontsize=18)
df_in.groupby('smoking')['age'].mean().sort_values(ascending=False).head(10).plot.bar(ax=axarr[1][1], fontsize=12)
axarr[1][1].set_title("Smoking Vs Age", fontsize=18)
df_in.groupby('smoking')['sbp'].mean().sort_values(ascending=False).plot.bar(ax=axarr[1][2], fontsize=12)
axarr[1][2].set_title("Smoking Vs SBP", fontsize=18)
df_in.groupby('smoking')['ldlc'].mean().sort_values(ascending=False).plot.bar(ax=axarr[1][3], fontsize=12)
axarr[1][3].set_title("Smoking Vs LDLC", fontsize=18)
plt.subplots_adjust(hspace=1.0)
plt.subplots_adjust(wspace=.5)
sns.despine()


# In[ ]:


#Multivariate Analysis
plt.figure(figsize=(12, 7))
sns.heatmap(df_in.drop(['tte','target','gender','smoking'],axis=1).corr(), annot = True, vmin = -1, vmax = 1)
plt.show()


# In[ ]:


get_kmeventditribution_plot(df_in=df_in,ttevariable="tte",eventvariable="target")


# In[ ]:


get_scatterplot(df_in=df_in,scattervar1='age',scattervar2='lpa')


# In[ ]:


get_grouped_box_go(df_in=df_in,boxvariable="lpa",groupcategoricalvariable = None)


# In[ ]:


get_grouped_box_go(df_in=df_in,boxvariable="lpa",groupcategoricalvariable = 'gender')


# In[ ]:





# In[ ]:





# In[ ]:


get_pie(df_in=df_in,piecategoricalvariable="gender")


# In[ ]:


get_correlation_heatmap(df_in=df_in[["lpa","age","sbp","ldlc"]])


# In[ ]:


fig=get_KaplanMeier_plot_withRisk(df_in=df_in,ttevariable="tte",eventvariable="target",titlename="KM Plot")


# In[ ]:


fig = get_KaplanMeier_group_plot_withRisk(df_in=df_in,groupvar="gender",ttevariable="tte",eventvariable="target",titlename="Km Plot")


# In[ ]:





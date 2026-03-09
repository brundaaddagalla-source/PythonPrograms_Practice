#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import pandas as pd
import seaborn as sns
import sklearn
import numpy as np
#import skfeature
import matplotlib.pyplot as plt


# In[ ]:


from sklearn.feature_selection import mutual_info_classif
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score, confusion_matrix,  roc_curve
from sklearn.feature_selection import SelectKBest
from sklearn.feature_selection import chi2
from sklearn.feature_selection import VarianceThreshold
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import RFE
from sklearn.feature_selection import SelectFromModel

from sklearn.linear_model import Lasso
from sklearn.model_selection import GridSearchCV, KFold


# In[ ]:


from mlxtend.feature_selection import SequentialFeatureSelector
from mlxtend.feature_selection import ExhaustiveFeatureSelector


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


import warnings
warnings.filterwarnings('ignore')


# In[ ]:


df_in = pd.read_csv('orgd1.csv')
df_in.rename(columns={'var1':'lpa','var2':'age','var3':'gender','var4':'sbp','var5':'ldlc','var6':'smoking','var7':'tte','var8':'target'},inplace=True)


# In[ ]:


df = df_in
#Inspect data
df.head()
df.info()
df.describe()


# In[ ]:


df["target"].value_counts().plot(kind="bar")


# In[ ]:


gdf1 = df.groupby(['target']).size().reset_index(name='counts')
gdf1["percent"] = gdf1['counts']*100/gdf1['counts'].sum()
print(gdf1)


# In[ ]:


get_information_value(data=df,target="target",prints=False)


# In[ ]:





# In[ ]:


#dummy Variable creation
df['gender_Male'] = np.where((df['gender']=="Male") ,1,0)
df['current_smoker'] = np.where((df['smoking']=="1_current smoker") ,1,0)
df['previously_smoked'] = np.where((df['smoking']=="2_previously smoked") ,1,0)
df['never_smoked'] = np.where((df['smoking']=="3_never smoked") ,1,0)
df["lpa_group"] = np.where((df['lpa'] < 65) ,0,np.where((df['lpa']>=65) & (df['lpa']<=10000) ,1,None))


# In[ ]:


df.head()


# In[ ]:


df = df.drop("smoking", axis = 1)
df = df.drop("gender", axis = 1) 
df = df.drop("lpa", axis = 1) 


# In[ ]:


df.head()


# In[ ]:


print(missing_values_table(df=df))


# In[ ]:


mean_ldlc = df['ldlc'].mean()
df['ldlc'].fillna(mean_ldlc, inplace=True)
mean_sbp = df['sbp'].mean()
df['sbp'].fillna(mean_sbp, inplace=True)


# In[ ]:


missing_values_table(df=df)


# In[ ]:


X = df.drop(['target', 'tte'], axis=1)
y = df['target']


# In[ ]:


print(X)


# In[ ]:


print(y)


# In[ ]:


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)


# In[ ]:


print(X_train)


# In[ ]:


print(X_test)


# In[ ]:


print(y_train)


# In[ ]:


print(y_test)


# In[ ]:


scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print(X_train_scaled)


# In[ ]:


penalty = 'l2'
solver = 'liblinear'
model = LogisticRegression(penalty=penalty, solver=solver, random_state=42)
model.fit(X_train_scaled, y_train)

# Make predictions for the future study
y_pred = model.predict(X_test_scaled)
y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]


# In[ ]:


accuracy_value = accuracy_score(y_test, y_pred)
roc_auc_score_value = roc_auc_score(y_test, y_pred_proba)
print(f"Accuracy: {accuracy_value:.2f}")
print(f"AUC-ROC: {roc_auc_score_value:.2f}")

cf_mat = confusion_matrix(y_test, y_pred)
print('Confusion matrix',"\n",cf_mat)


# In[ ]:


X_test_scaled = scaler.transform(X_test)
y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
test_predictions = X_test
test_predictions['Event_probability_model_prediction'] = y_pred_proba
print(test_predictions)


# In[ ]:


def plot_roc_curve(true_y, y_prob):
    """
    plots the roc curve based of the probabilities
    """

    fpr, tpr, thresholds = roc_curve(true_y, y_prob)
    plt.plot(fpr, tpr)
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')


# In[ ]:


plot_roc_curve(true_y=y_test, y_prob=y_pred_proba)


# In[ ]:


#information gain
Y=y
importances = mutual_info_classif(X, Y)
feat_importances = pd.Series(importances, X.columns[0:len(X.columns)])
feat_importances.plot(kind='barh', color = 'teal')
plt.show()


# In[ ]:


#chi-square test
# Convert to categorical data by converting data to integers
X_cat = X.astype(int)
# Three features with highest chi-squared statistics are selected
chi2_features = SelectKBest(chi2, k=3)
X_kbest_features = chi2_features.fit_transform(X_cat, Y)
# Reduced features
print('Original feature number:', X_cat.shape[1])
print('Reduced feature number:', X_kbest_features.shape[1])


# In[ ]:





# In[ ]:


# #fisher score
# # Calculating scores
# ranks = fisher_score.fisher_score(X, Y)
# # Plotting the ranks
# feat_importances = pd.Series(ranks, X.columns[0:len(X.columns)-0])
# feat_importances.plot(kind='barh', color='teal')
# plt.show()


# In[ ]:


#correlation
# Correlation matrix
cor = df.corr()
# Plotting Heatmap
plt.figure(figsize=(10,6))
sns.heatmap(cor, annot=True)
plt.show()


# In[ ]:


print(df.columns)


# In[ ]:


#variance threshlod
# Resetting the value of X to make it non-categorical
#X = array[:, 0:8]
X = df[['age', 'sbp', 'ldlc']]
v_threshold = VarianceThreshold(threshold=200)
v_threshold.fit(X)  # fit finds the features with zero variance
v_threshold.get_support()


# In[ ]:


#Mean Absolute Difference (MAD)
# Calculate MAD
mean_abs_diff = np.sum(np.abs(X - np.mean(X, axis=0)), axis=0) / X.shape[0]
# Plot the bar chart
plt.bar(np.arange(X.shape[1]), mean_abs_diff, color='teal')
plt.xlabel("Feature Index")
plt.ylabel("Mean Absolute Deviation")
plt.title("MAD for Each Feature")
plt.show()


# In[ ]:


#Dispersion Ratio

# Given data (replace with your actual data)
X=df[['age', 'sbp', 'ldlc']]
y=df[['target']]

# Calculate arithmetic mean
am = np.mean(X, axis=0)
# Calculate geometric mean
gm = np.power(np.prod(X, axis=0), 1 / X.shape[0])
# Calculate ratio of arithmetic mean and geometric mean
disp_ratio = am / gm
# Plot the bar chart
plt.bar(np.arange(X.shape[1]), disp_ratio, color='teal')
plt.xlabel("Index")
plt.ylabel("Arithmetic Mean / Geometric Mean")
plt.title("Ratio of Arithmetic Mean and Geometric Mean")
plt.show()
disp_ratio


# In[ ]:


print(X_train)


# In[ ]:


#Forward Feature Selection

X=df[['age', 'sbp', 'ldlc', 'gender_Male',  'lpa_group','current_smoker','previously_smoked', 'never_smoked']] 
y=df[['target']]

# X.info()
X = X.astype(float)
# X.info()

# Create a logistic regression model with class weight balancing
lr = LogisticRegression(class_weight='balanced', solver='lbfgs', random_state=42, n_jobs=-1, max_iter=500)

# Create a Sequential Feature Selector object using a logistic regression model
# k_features='best' selects the optimal number of features
# forward=True indicates forward feature selection
# n_jobs=-1 uses all available cores for parallel processing
ffs = SequentialFeatureSelector(lr, k_features='best', forward=True, n_jobs=-1)

# Fit the Sequential Feature Selector to the data
ffs.fit(X, y)

# Get the selected features
features = list(ffs.k_feature_names_)
print(features)
# # Convert feature names to integers (if necessary)
# features = list(map(int, features))


# # Fit the logistic regression model using only the selected features
# lr.fit(X_train[:, features], y_train)

# # Make predictions on the training data using the selected features
# y_pred = lr.predict(X_train[:, features])


# In[ ]:


# Import necessary libraries
# Create a logistic regression model with class weight balancing
lr = LogisticRegression(class_weight='balanced', solver='lbfgs', random_state=42, n_jobs=-1, max_iter=500)

# Fit the logistic regression model to the data
print(lr.fit(X, y))

# Create a Sequential Feature Selector object using the logistic regression model
# k_features='best' selects the optimal number of features
# forward=False indicates backward feature selection
# n_jobs=-1 uses all available cores for parallel processing
bfs = SequentialFeatureSelector(lr, k_features='best', forward=False, n_jobs=-1)

# Fit the Sequential Feature Selector to the data
print(bfs.fit(X, y))

# Get the selected features
features = list(bfs.k_feature_names_)
print(features)
# Convert feature names to integers (if necessary)
#features = list(map(int, features))

# Fit the logistic regression model using only the selected features
lr.fit(X_train.loc[:, features], y_train)

# Make predictions on the training data using the selected features
y_pred = lr.predict(X_train.loc[:, features])


# In[ ]:





# In[ ]:


#Exhaustive Feature Selection

# Import necessary libraries

# Create an Exhaustive Feature Selector object using a Random Forest classifier
# min_features=4 sets the minimum number of features to consider
# max_features=8 sets the maximum number of features to consider
# scoring='roc_auc' specifies the scoring metric
# cv=2 specifies the number of cross-validation folds
efs = ExhaustiveFeatureSelector(RandomForestClassifier(), min_features=4, max_features=8, scoring='roc_auc', cv=2)

# Fit the Exhaustive Feature Selector to the data
efs.fit(X, y)

# Print the selected features
selected_features = X_train.columns[list(efs.best_idx_)]
print(selected_features)

# Print the final prediction score
print(efs.best_score_)


# In[ ]:


#Recursive Feature Elimination
# Import necessary libraries

# Create a Recursive Feature Elimination object using a logistic regression model
# n_features_to_select=7 specifies the number of features to select
rfe = RFE(lr, n_features_to_select=7)

# Fit the Recursive Feature Elimination object to the data
rfe.fit(X_train, y_train)

# Make predictions on the training data using the selected features
y_pred = rfe.predict(X_train)

#rfe.feature_names_in_
#rfe.support_


# In[ ]:





# In[ ]:





# In[ ]:


#Using GridSearchCV to find the best hyperparameter.
X=df[['age', 'sbp', 'ldlc', 'gender_Male',  'lpa_group','current_smoker','previously_smoked', 'never_smoked']] 
y=df[['target']]

# parameters to be tested on GridSearchCV
params = {"alpha":np.arange(0.00001, 10, 500)}

# Number of Folds and adding the random state for replication
kf=KFold(n_splits=5,shuffle=True, random_state=42)

# Initializing the Model
lasso = Lasso()

# GridSearchCV with model, params and folds.
lasso_cv=GridSearchCV(lasso, param_grid=params, cv=kf)
lasso_cv.fit(X, y)
print("Best Params {}".format(lasso_cv.best_params_))


# In[ ]:


names=X.columns
print("Column Names: {}".format(names.values))
#Using Lasso Regressor to plot the best features.

# calling the model with the best parameter
lasso1 = Lasso(alpha=0.00001)
lasso1.fit(X_train, y_train)

# Using np.abs() to make coefficients positive.  
lasso1_coef = np.abs(lasso1.coef_)

# plotting the Column Names and Importance of Columns. 
plt.bar(names, lasso1_coef)
plt.xticks(rotation=90)
plt.grid()
plt.title("Feature Selection Based on Lasso")
plt.xlabel("Features")
plt.ylabel("Importance")
plt.ylim(0, 0.15)
plt.show()


# In[ ]:


#Random Forest Importance

# Import necessary libraries
X=df[['age', 'sbp', 'ldlc', 'gender_Male', 'current_smoker','previously_smoked', 'never_smoked', 'lpa_group']]
y=df[['target']]
# Create a Random Forest classifier with your hyperparameters
model = RandomForestClassifier(n_estimators=340)

# Fit the model to the data
model.fit(X, y)

# Get the importance of the resulting features
importances = model.feature_importances_

# Create a data frame for visualization
final_df = pd.DataFrame({'Features': pd.DataFrame(X).columns, 'Importances': importances})
final_df.set_index('Importances')

# Sort in ascending order for better visualization
final_df = final_df.sort_values('Importances')
final_df.set_index("Features", inplace=True)
# Plot the feature importances in bars
final_df.plot.bar(color='teal')
final_df


# In[ ]:





# In[ ]:





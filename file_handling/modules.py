import os
import re
import math
import json
import base64
import random
import datetime
import nbformat
import warnings
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.figure_factory as figfac
import plotly.graph_objects as go
import plotly.express as px
import plotly.io as pio
pio.renderers.default = 'iframe'

from datetime import datetime, date, timedelta
from scipy import stats
from scipy.stats import chi2_contingency, skew, beta, norm
import statsmodels.api as sm
import statsmodels.formula.api as smf

from pandas.api.types import (
    is_numeric_dtype, is_string_dtype, 
    is_object_dtype, is_categorical_dtype
)

from lifelines import KaplanMeierFitter, CoxPHFitter
from lifelines.utils import median_survival_times
from lifelines.statistics import pairwise_logrank_test, proportional_hazard_test
from lifelines.plotting import add_at_risk_counts

from sklearn.feature_selection import mutual_info_classif, SelectKBest, chi2, VarianceThreshold, RFE, SelectFromModel
from sklearn.model_selection import train_test_split, GridSearchCV, KFold
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression, Lasso
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score, confusion_matrix, roc_curve
from mlxtend.feature_selection import SequentialFeatureSelector, ExhaustiveFeatureSelector

# Optional Feature Selection module (requires installation)
# from skfeature.function.similarity_based import fisher_score

warnings.filterwarnings('ignore')

print("ILOVEYOU")

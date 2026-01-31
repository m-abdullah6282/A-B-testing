import numpy as np
import pandas as pd
from scipy.stats import norm
import seaborn as sns
import matplotlib.pyplot as plt

df_ab_test=pd.read_csv('ab_test_click_data.csv')
print(df_ab_test.head())

print(df_ab_test.describe())

print(df_ab_test.groupby("group")["click"].sum())      
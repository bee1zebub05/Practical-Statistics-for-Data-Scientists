import pandas as pd
import numpy as np
import wquantiles
from scipy.stats import trim_mean
state = pd.read_csv('table1_2.csv')
print('Mean:', 
      state['Population'].mean() )
print('Trim mean:', 
      trim_mean(state['Population'], 0.1) )
print('Median:', 
      state['Population'].median())

print('Weighted mean:',
       np.average(state['Murder_rate'], weights= state['Population']))
print('Weighted median:',
      wquantiles.median(state['Murder_rate'], weights= state['Population']))
#Set-ExecutionPolicy Unrestricted -Scope Process    
#myenv\Scripts\activate    
#python ProjectCode.py   

#################################
#CAMERON CARTER AND CHAUCER IHRIG
#CSC375 FINAL PROJECT
#################################

import pandas as pd

#Import
MergedData = pd.read_feather('MergedDataset.feather')

#Verification
print(MergedData)
print(MergedData.columns)




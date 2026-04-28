#Set-ExecutionPolicy Unrestricted -Scope Process    
#myenv\Scripts\activate    
# python DatasetCompilation.py   

import pandas as pd 
print("imports completed. Beginning dataset reading...")


#--------------------------------------------------
tags = pd.read_csv(r'steam-insights-main\tags.csv')
print("tags read successfully")

categories = pd.read_csv(r'steam-insights-main\categories.csv')
print("categories read successfully")

descriptions = pd.read_csv(r'steam-insights-main\descriptions.csv', on_bad_lines='skip')
print("descriptions read successfully")

games = pd.read_excel(r'steam-insights-main\games.xlsx')
print("games read successfully")

genres = pd.read_excel(r'steam-insights-main\genres.xlsx')
print("genres read successfully")

promotional = pd.read_excel(r'steam-insights-main\promotional.xlsx')
print("promotional read successfully")

reviews = pd.read_excel(r'steam-insights-main\reviews.xlsx')
print("reviews read successfully")

steamspy_insights = pd.read_excel(r'steam-insights-main\steamspy_insights.xlsx')
print("steamspy_insights read successfully")
print("Dataset reading completed. Beginning dataset combination...")









print(tags.loc[10]) # prints out row 12
print(tags["tag"]) # prints out tag colounm
print(tags[tags["tag"] == "Singleplayer"]) # filters data set to games with Singleplayer tag
print(tags[tags["app_id"] == 105600]) # filters data to game with app_id 105600

"""
Workflow:
Null catching: tags = tags[app_id != null] (for each df)
define key column as app_id
inner join: result = pd.merge(tags, categories, how='inner', on=['app_id',)
"""

#drop rows without app_id throughout
dfs = [tags, categories, games, steamspy_insights]
dfs = [df.dropna(subset=['app_id']) for df in dfs]
print("Finished dropping rows")

#app_id to int
for df in dfs:
    df['app_id'] = df['app_id'].astype(int)
print("Finished converting app_id to int")

#Merge all datasets
MergedData = dfs[0]
for df in dfs[1:]:
    MergedData = MergedData.merge(df, on='app_id', how='inner')
print("Finished inner join")

#Check if it worked
print(MergedData.info())  # Check final structure
print(MergedData.head())  # Preview first few rows 
print(MergedData[1:20])  # Preview first few rows 
print("Dataset combination completed. Beginning dataset download...")


for col in MergedData.select_dtypes(include=['object']).columns:
    MergedData[col] = MergedData[col].astype(str)
#MergedData.to_feather('MergedDataset.feather')
print("Dataset download completed. End of Code! Use this file for analysis later.")

#Import
#MergedData = pd.read_feather('MergedDataset.feather')

#Verification
print(MergedData.head())
print(MergedData.columns)

MergedData = MergedData['app_id', 'tag', 'category', 'name', 'release_date', 'is_free',
       'price_overview', 'type', 'developer', 'publisher', 'owners_range', 'playtime_average_forever',
       'playtime_median_forever', 'price', 'initial_price', 'discount', 'genres']
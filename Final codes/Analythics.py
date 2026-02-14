import pandas as pd

filePath = 'CarbonEmission_dataset.csv'
data = pd.read_csv(filePath)

nonNumericalCols = ['Date'] + ['Country'] + ['Region']

statistics = { }

for col in data.columns:
    if col not in nonNumericalCols:
        statsData = data[col]
        
        statistics[col] = {
            'Mean':statsData.mean(),
            'Median':statsData.median(),
            'Max':statsData.max(),
            'Min':statsData.min()}
print(statistics)        
        

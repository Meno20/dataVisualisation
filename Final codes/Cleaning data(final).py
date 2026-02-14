import pandas as pd

#Opening and reading the initial dataset
inputFile = 'Carbon_(CO2)_Emissions_by_Country.csv'
df = pd.read_csv(inputFile)

#defining my selected countries
countriesSelected = ( (df['Country'] == 'Canada')|
                      (df['Country'] == 'China')|
                      (df['Country'] == 'India')|
                      (df['Country'] == 'Russia')|
                      (df['Country'] == 'Japan')|
                      (df['Country'] == 'Indonesia')|
                      (df['Country'] == 'Germany')|
                      (df['Country'] == 'Iran')|
                      (df['Country'] == 'SouthKorea')|
                      (df['Country'] == 'Saubi Arabia')|
                      (df['Country'] == 'Mexico')|
                      (df['Country'] == 'Australia')|
                      (df['Country'] == 'United Kingdom')|
                      (df['Country'] == 'Italy')|
                      (df['Country'] == 'Ireland')|
                      (df['Country'] == 'United States'))
#condition to filter old data
dateSelected = df['Date'] >2008

#combining the two conditions for writing into a new file.
selectRows = df[countriesSelected & dateSelected]

#naming my output file
outputFile = 'CarbonEmission_dataset.csv'

#writing the selected data into the new file.
selectRows.to_csv(outputFile, index = False)

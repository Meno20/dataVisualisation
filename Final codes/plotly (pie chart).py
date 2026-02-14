import pandas as pd
import plotly.graph_objects as go
import numpy as np
import plotly

csv_file = "CarbonEmission_dataset.csv"

df = pd.read_csv(csv_file)

#list storing all sums
total_emission = []

#Oceania
condition1 = df['Region'] == 'Oceania'
#filtering data on the condition
filtered_data = df[condition1]
#appendig data filtered into a list
co2_data_oceania = filtered_data ['Kilotons of Co2'].tolist()
#adding the values in the list together
add1= sum(co2_data_oceania)
print(add1)
#appending sum to the original list 
total_emission.append(add1)

#Americas
condition2 = df['Region'] == 'Americas'   
filtered_data = df[condition2]
co2_data_americas = filtered_data ['Kilotons of Co2'].tolist()
add2= sum(co2_data_americas)
print(add2)
total_emission.append(add2)

#Asia
condition3 = df['Region'] == 'Asia'   
filtered_data = df[condition3]
co2_data_asia = filtered_data ['Kilotons of Co2'].tolist()
add3= sum(co2_data_asia)
print(add3)
total_emission.append(add3)

#Europe
condition4 = df['Region'] == 'Europe'   
filtered_data = df[condition4]
co2_data_europe = filtered_data ['Kilotons of Co2'].tolist()
add4= sum(co2_data_europe)
print(add4)
total_emission.append(add4)

#print(total_emission)

#labels for each set of data
mylabels = ['Oceania', 'Americas', 'Asia','Europe']

#additional data under each category
countries = [['Australia'],
             ['USA', 'Canada','Mexico'],
             ['China','India','Indonesia','Iran','Japan'],
             ['Germany','Ireland','Italy','Russia','United Kingdom']
             ]
#create a joined list of strings
countries_strings = [', '.join(c) for c in countries]

#create pie chart
fig = go.Figure(data=[go.Pie(
      labels=mylabels,
      values=total_emission,
      #basic information
      hoverinfo = 'label+value+percent', 
      hovertemplate =
                  '<b>%{label}</b><br>' +
                  'Value: %{value}<br>' +
                  'Percentage: %{percent:.2%}<br>' +
                  'Countries: %{customdata}<br>' +  
                  '<extra></extra>',
    # Use customdata for countries  
    customdata=countries_strings )])
fig.show()

#save chart as html
#save graph
plotly.offline.plot(fig, filename='piechart.html')
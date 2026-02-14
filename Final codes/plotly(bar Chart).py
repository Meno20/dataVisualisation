import pandas as pd
import plotly
import plotly.graph_objects as go

df = pd.read_csv('CarbonEmission_Dataset.csv')

# Select rows where year is 2019, 2018 and 2017
selected_rows = df[df['Date'].isin([2017,2018,2019])]

# Convert the selected rows to a list
result = selected_rows.values.tolist()
countries = [row[0] for row in result]  # First column: Names
carbonEmission = [row[3] for row in result]

#print(countries)
#print(carbonEmission)

# Create a bar chart
fig = go.Figure()
# Create bar for each year
for year in [2017, 2018, 2019]:
    year_data = selected_rows[selected_rows['Date'] == year]
    fig.add_trace(go.Bar(name=str(year), x=year_data['Country'], y=year_data['Kilotons of Co2']))
    
# Customize layout
fig.update_layout(
    title='Carbon Emission in 2019',
    xaxis_title='Countries',
    yaxis_title='Kilotons per Co2',
    
)

# Show the figure
fig.show()

#save graph
plotly.offline.plot(fig, filename='barchart.html')

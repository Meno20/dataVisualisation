import plotly.express as px
import pandas as pd
import plotly

df = pd.read_csv('CarbonEmission_Dataset.csv')

# Select rows where year is 2019
selected_rows = df[df['Date']== 2019]

# Convert the selected rows to a list
result = selected_rows.values.tolist()
countries = [row[0] for row in result]  
carbonEmission = [row[3] for row in result]

print(carbonEmission)
print(countries)

#create  DataFrame
data = pd.DataFrame({
    'Country': countries,
    'Carbon Emission': carbonEmission
})

#create map
fig = px.choropleth(
    data_frame = data,
    locations= 'Country',
    #specifies how the locations in  the dataset should be interpreted when mapping them to geographical areas on the plot.
    locationmode = 'country names',
    color = 'Carbon Emission',
    color_continuous_scale = 'Viridis',
    #set variable specify geographical area
    #control the extent of the map displayed
    scope = 'world',
    labels = {'Carbon Emission': 'Carbon Emission (Per Kiloton)'},
    title = 'Carbon Emission in 2019'
    )

#Show map
fig.show()

#save figure as html
plotly.offline.plot(fig, filename='choroplethmap.html')
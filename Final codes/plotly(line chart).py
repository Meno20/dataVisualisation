import pandas as pd
import plotly
import plotly.graph_objects as go


# Load the CSV dataset (replace 'your_file.csv' with your actual file path)
df = pd.read_csv('CarbonEmission_Dataset.csv')

# Display the first few rows of the dataset to understand its structure
print(df.head())

# Ensure that your DataFrame has 'Year', 'Country', and 'Carbon Emissions' columns
# e.g., df.columns = ['Year', 'Country', 'Carbon Emissions']

# Calculate total carbon emissions for each country
# You can also use df.groupby(['Country']).mean() if you want the average emissions.
total_emissions = df.groupby('Country')['Kilotons of Co2'].sum().reset_index()

# Sort the countries based on total emissions
sorted_countries = total_emissions.sort_values(by='Kilotons of Co2', ascending=False)

# Create a plotly figure
fig = go.Figure()

# Loop through sorted countries to plot emissions
for country in sorted_countries['Country']:
    country_data = df[df['Country'] == country]  # Filter for that country
    fig.add_trace(go.Scatter(
        x=country_data['Kilotons of Co2'],
        y=country_data['Date'],
        mode='lines+markers',
        name=country  # Name of the line in the legend
    ))

# Customize the layout of the chart
fig.update_layout(
    title='Carbon Emissions by Country Over the Years',
    xaxis_title='Year',
    yaxis_title='Carbon Emissions (in metric tons)',
    legend_title='Country',
    template='plotly_white'
)

# Show the figure
fig.show()

#save chart
plotly.offline.plot(fig, filename='linechart.html')
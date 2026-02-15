from bs4 import BeautifulSoup
import csv

# Open the file in read mode using "with" to ensure it gets closed properly
with open('CarbonEmission_Dataset.csv', 'r') as filename:
    # Create object
    file = csv.DictReader(filename)

    # Creating empty lists
    dates_in_dataset = []
    countries_in_dataset = []

    # Iterating over each column and appending into the empty lists
    for col in file:
        dates_in_dataset.append(float(col['Date']))
        countries_in_dataset.append(col['Country'])

# Sort the dates
dates_in_dataset.sort()
#print(dates_in_dataset)

# Counting each unique country in the dataset
unique_countries = set(countries_in_dataset)
number_of_countries = len(unique_countries)

max_year = max(dates_in_dataset)

# Load existing html webpage
with open("recc.html", "r") as f:
    soup = BeautifulSoup(f, 'html.parser')

# defining specific place to update
update_div = soup.find(id="recommendation-1")
if update_div is None:
    update_div = soup.new_tag("div", id="recommendation-1")
    soup.body.append(update_div)

# Update its content based on max year
if max_year >= 2023:
    update_div.string = f"You have updated date up to {max_year}. This is a very reliable dataset and analysis."
elif max_year <= 2023:
    update_div.string = f"This dataset only has data until {max_year}. This is a bit outdated; I recommend using newer data."
else:
    print("What a dataset")

# Handling the second recommendation
update_div2 = soup.find(id="recommendation-2")
if update_div2 is None:
    update_div2 = soup.new_tag("div", id="recommendation-2")
    soup.body.append(update_div2)

# Update its content based on number of countries
if number_of_countries > 97:
    update_div2.string = f"Great!! The dataset has data on {number_of_countries} countries, which gives an almost overall picture."
elif number_of_countries < 97:
    update_div2.string = f"Only {number_of_countries} countries. This is not a very accurate representation of CO2 emissions in the world. I recommend using a dataset with more countries to help draw proper analysis."
else:
    update_div2.string = "Half is always a safe bet for an average representation!"

# Save the updated recc html back to file
with open("recc.html", "w") as f:
    f.write(str(soup))
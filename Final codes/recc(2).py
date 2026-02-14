import pandas as pd
import csv


#is the data upto date

#opening the file in read mode
filename = open('CarbonEmission_Dataset.csv')

#creating object
file = csv.DictReader(filename)

#creating empty lists
dates_in_dataset = []
countries_in_dataset = []

#iterating over each column and appending into the empty lists
for col in file:
    dates_in_dataset.append(float(col['Date']))
    countries_in_dataset.append(col['Country'])


dates_in_dataset.sort()
print(dates_in_dataset)

#counting each unique country in the dataset
unique_countries = set(countries_in_dataset)
number_of_countries = len(unique_countries)
print(number_of_countries)

print(countries_in_dataset)


max_year = max(dates_in_dataset)
#print(max_year)

if max_year >= 2023:
    print(f"You have updated date upto {max_year}. This is a very reliable dataset and analysis")
elif max_year <= 2023:
    print(f" This dataset only have data until {max_year}. This is a bit outdated, I reccomend using newer data")
else:
    print(f"What a dataset")

if number_of_countries > 97:
    print(f"Great!! the dataset have data on {number_of_countries} which gives an alomst overall picture ")
elif number_of_countries < 97:
    print(f"Only {number_of_countries} Countries. This is not a very accurate representation of Co2 emission in the world. I reccomend using a dataset with more countries to help draw proper analysis.")
else:
    print("Half is always a safe bet for an average representation!!")
    

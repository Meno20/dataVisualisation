import csv


filename = open('CarbonEmission_Dataset.csv')

file = csv.DictReader(filename)

#creating empty list
emissions =[]
countries = []
#iterating through the column and appending into the list'emissions'
for col in file:
    emissions.append(float(col['Kilotons of Co2']))
    countries.append(col['Country'])

#sort list in ascending order
emissions.sort()
print('Emissions:',emissions)

#find average
emissions_total = sum(emissions)
count=len(emissions)
mean = emissions_total/count
print(f"The mean of the list is: {mean}")

#find median
mid_value = len(emissions) // 2
median = (emissions[mid_value] + emissions[~mid_value]) / 2
 
# Printing result 
print(f"Median of list is: {median}" )

min_value = min(emissions)
max_value = max(emissions)
print(f"Minimum value of carbon emission in dataset {min_value}")
print(f"Maximum value of carbon emission in dataset {max_value}")

 
print('Countries:',countries)
#analytics of the country column
unique_countries = set(countries)
number_of_countries = len(unique_countries)

#finding total number of countries in the dataset
print(f"Total number of countries in the dataset:{number_of_countries}")








     
        

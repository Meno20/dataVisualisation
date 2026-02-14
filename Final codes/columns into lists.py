import csv

#opening the file in read mode
filename = open('CarbonEmission_Dataset.csv')

#creating object
file = csv.DictReader(filename)

#creating empty lists
countryName = []
regionName =[]
emissions =[]
#iterating over each column and appending into the empty lists
for col in file:
    countryName.append(col['Country'])
    regionName.append(col['Region'])
    emissions.append(col['Kilotons of Co2'])
    
countryName.sort()

america = countryName[155:165]
print(america)

sortedEmissions = emissions[155:165]
print(sortedEmissions)


print('Country:',countryName)
#print('Region:',regionName)
#print('Emissions:',emissions)

#emissions.sort()
# minValue = emissions[0]
# maxValue = emissions[0]
# 
# #iterate to find maximum and minimum values
# for item in emissions:
#     if item < minValue:
#         minValue = item
#     if item >maxValue:
#         maxValue = item

minValue = min(emissions)
maxValue = max (emissions)
        
print(minValue, maxValue)

import pandas as pd

#if carbon emission in 2018> 2019 ireland is taking steps to reduce carbon emission and its working!!!!

df = pd.read_csv('CarbonEmission_Dataset.csv')

#selecting rows from dataset
selected_country1 = 'Ireland'
year19 = 2019
year18 = 2018

#appending into lists
filtered_data1 = df[(df['Country'] == selected_country1) & (df['Date'] == year19)]
#print(filtered_data1)
filtered_data2 = df[(df['Country'] == selected_country1) & (df['Date'] == year18)]
#print(filtered_data2)
 
#seperating Co2 emissions from list of data 
emission_2019 = filtered_data1['Kilotons of Co2'].values[0] 
emission_2018 = filtered_data2['Kilotons of Co2'].values[0]

#if statement to carry out reccomendations
if emission_2018 > emission_2019:
    print(f"Carbon Emission in Ireland in 2018: {emission_2018} Carbon Emission in Ireland in 2018: {emission_2019} ")
    print("Ireland is taking steps to reduce carbon emission and it's working!!!")
elif emission_2018 < emission_2019:
    print(f"Carbon Emission in Ireland in 2018: {emission_2018} Carbon Emission in Ireland in 2018: {emission_2019} ")
    print("Emission have increased from 2018 to 2019.The government should take more incentives to reduce Co2 Emission") 
else:
    print(f"Carbon Emission in Ireland in 2018: {emission_2018} Carbon Emission in Ireland in 2018: {emission_2019} ")
    print("Co2 Emission has stayed the same")
#     

#comparing metric tons per capita between usa and china
total_perCapita_usa = []
total_perCapita_china = []

condition1 = df['Country'] == 'United States'   
filtered_data = df[condition1]
co2_data_americas = filtered_data ['Metric Tons Per Capita'].tolist()
add1= sum(co2_data_americas)
#print(add1)
total_perCapita_usa.append(add1)


condition2 = df['Country'] == 'China'   
filtered_data = df[condition2]
co2_data_china = filtered_data ['Metric Tons Per Capita'].tolist()
add2= sum(co2_data_china)
#print(add2)
total_perCapita_china.append(add2)

difference = add1-add2
print(difference)

if total_perCapita_usa > total_perCapita_china:
    print(f"Metric tons PerCapita in China: {total_perCapita_china} Metric tons PerCapita in The USA: {total_perCapita_usa} ")
    print("The USA has emitted {difference} Co2 per person over the course of 10 years compared to China. They need to invest more in Renewable energy")
elif total_perCapita_usa < total_perCapita_china:
    print("China has a higher rate of Co2 emission per person compared to the USA. The chinese government should enforce regulatory rules in industries")
else:
    print("Both China and the USA has similar emission of Carbon Dioxide per person. What steps are the government taking to reduce negative impacts")
#Analyses uber rides

import csv

total_earnings = 0
total_rides = 0
best_ride = 0

morning = 0 
afternoon = 0 
night = 0

with open('rides.csv', newline='') as file:                   #open a file with uber rides datas of a randon user
  reader = csv.DictReader(file)

  for x in reader:
    price = float(x['price'])
    hour = int(x['time'].split(':')[0])
                                                              #read the price, hour and adds both like total earnings, total rides and which time of the day it was made
    total_earnings += price
    total_rides += 1
    
    if price > best_ride:
      best_ride = price                                       #interpret which was the best ride

    if hour < 12:
      morning += price
    elif hour < 18:
      afternoon += price
    else:
      night += price

average = total_earnings / total_rides                        #average earnings per ride

print('Total earnings: ', total_earnings)
print(f'Average per ride: {average:.2f}' )
print('Best ride: ', best_ride)

print('Morning earnings:', morning)
print('Afternoon earnings: ', afternoon)
print('Night earnings: ', night)

input('press enter to exit...')
#Experiment 1 of intro to aiml lab sem 5
import numpy as np

print("\033[1m\n24 HOUR WEATHER REPORT OF 30 DAYS\n\033[0m")
#a=np.empty(720)
a=np.random.randint(8,30,720)
#print(a.size, a.shape)

a.resize(30,24) #dataset
#print(a.size, a.shape)
#print(a)

average=np.mean(a,axis=1)
print("Average Daily Tempratures: ", average)
#print(average.size, average.shape)
print()

dailymaxtemp=a.max(axis=1)
dailymintemp=a.min(axis=1)
print("Daily maximum temprature: ", dailymaxtemp)
print("Daily minimum temprature: ", dailymintemp)

highesttemp=a.max()
lowesttemp=a.min()
print("\nHighest temprature recorded: ", highesttemp)
print("Lowest temprature recorded: ", lowesttemp)

print("\nStandard Deviation: ",a.std())

monthlyav=a.mean()
print("\nMontly average: ",a.mean())
#print("Montly average: ",average.mean())

print("\nTempratures greater than the monthly average: ",a[a > monthlyav])

hottestdaytemp=average.max()
hotday=average.argmax()

print("\nHottest day is day ",hotday+1, ", with an average temprature of ", hottestdaytemp)
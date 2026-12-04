
import csv

with open(r"C:\Users\Vighnesh Sarang\OneDrive\Desktop\python\enhanced_health_data.csv", newline='') as csvfile:
    data = csv.reader(csvfile, delimiter=',')
    for row in data:
        print(row)  

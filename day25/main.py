import pandas

# data = pandas.read_csv("./weather_data.csv")
# average_temperature = data["temp"].mean()
# print(average_temperature)
# temp_max = data["temp"].max()
# print(f"Temperature Max: {data['temp'].max()}")

#Get data in Row
# print(data[data.day == "Monday"])

# Get row with maximum temperature
# print(data[data.temp == temp_max])
# monday = data[data.day == "Monday"]
# print(f"Monday's temperature in Fahrenheit is: {monday.temp[0] * 1.8 + 32}F")

data = pandas.read_csv("./2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
colors_dict = data["Primary Fur Color"].value_counts().to_dict()

result_list = {
    "Fur Color": colors_dict.keys(),
    "Count": colors_dict.values()
}

result = pandas.DataFrame(result_list)
result.to_csv("squirrel_count.csv")
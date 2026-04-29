import requests,json
api_key = "b7b630857c0a6e2f95b404afcd18ee46"
city_name = str(input("Enter your city name : "))
if len(city_name) >=2:
    pass
else:
    print("Invalid\n")
url = f"https://api.openweathermap.org/data/2.5/forecast?q={city_name}&appid={api_key}&units=metric"
response = requests.get(url)
data = response.json()
# print(json.dumps(data , indent=2))

def good_time(item):
    date = item["dt_txt"]
    temp = item["main"]["temp"]
    humidity = item["main"]["humidity"]
    weather = item["weather"][0]["main"]

    if 10 <= temp <= 30 and humidity < 80 and weather != "Rain":
        return f"On {date} temperature will be {temp} Degree Celsius, Good for running"
    return None
for items in data["list"]:
    result = good_time(items)
    if result:
        print(result)
    
    

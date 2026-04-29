# Weather API CLI (Python)

A command-line Python application that fetches real-time weather data using the OpenWeather API. This project demonstrates practical API integration, JSON parsing, and user input handling in a clean and structured way.

---

## Overview

This project allows users to input a city name and retrieve current weather details such as temperature and weather condition. It is designed to help developers understand how external APIs work and how to process JSON data in Python.

---

## Features

- Fetch real-time weather data by city name
- Display:
  - Temperature (in Celsius)
  - Weather condition (e.g., Clear, Clouds, Rain)
- Simple command-line interface
- Beginner-friendly and easy to extend
- Lightweight and fast execution

---

## Tech Stack

- Python 3.x  
- `requests` library  
- OpenWeather API  

---

## How It Works

1. The user enters a city name.
2. The program builds an API request URL using:
   - `q` → city name  
   - `appid` → API key  
   - `units=metric` → temperature in Celsius  
3. A GET request is sent to the OpenWeather API.
4. The API returns a JSON response.
5. The program extracts:
   - `weather[0]["main"]` → weather condition  
   - `main["temp"]` → temperature  
6. The results are printed in a readable format.

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/weather-api-cli-python.git
cd weather-api-cli-python
2. Install dependencies
pip install requests
Usage
Open weather.py
Add your API key:
api_key = "YOUR_API_KEY"
Run the program:
python weather.py
Enter a city name when prompted
Example Output
Enter your city name: Lahore

City: Lahore
Temperature: 30°C
Weather: Clear
Project Structure
weather-api-cli-python/
│
├── weather.py
├── README.md
└── requirements.txt

requirements.txt

requests
Code Explanation

The program uses the requests library to send an HTTP GET request to the OpenWeather API.

The response is received in JSON format.
JSON data is converted into a Python dictionary.

Weather data is accessed using:

weather = data["weather"][0]["main"]
"weather" is a list → [0] selects the first item
"main" gives the weather condition

Temperature is accessed using:

temp = data["main"]["temp"]
Concepts Covered
REST API integration
HTTP requests (GET)
JSON parsing
Python dictionaries and lists
CLI input/output
Data extraction logic
Limitations
No handling for invalid city names
No handling for network/API errors
Limited output data
Future Improvements
Add error handling (invalid input, failed requests)
Add unit selection (Celsius/Fahrenheit)
Show more data (humidity, wind speed)
Convert into a web app using Flask or FastAPI
Add logging system
Improve CLI formatting
API Reference

OpenWeather API:
https://openweathermap.org/api

License

This project is for educational purposes and open-source use.

Author

Developed to practice API usage and Python fundamentals.


---

This is now structurally complete. If you push this with even minor upgrades (error handling + better output), it sto

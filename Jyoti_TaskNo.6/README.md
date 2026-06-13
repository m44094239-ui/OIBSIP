# BASIC WEATHER APP USING PYTHON

## Description
This is a simple Weather Application developed using Python. The application uses the OpenWeather API to fetch real-time weather information for a city entered by the user.

## Features
- Get current weather details of any city
- Display temperature in celsius
- Display humidity percentage
- Show weather conditions 
- Handle invalid city names
- Handle internet connection errors

## Technologies Used
- python
- Requests Library
- OpenWeather API

## Requirements
Install the required library:
pip install requests

## API Used
OpenWeather API is used to retrieve weather information.

## How to Run
1. Install Python and the Requests library.
2. Save the program as weather_app.py.
3. Open the terminal in the project folder.
4. Run the program: python weather_app.py
5. Enter the city name when prompted.

## Example Output
-- Basic Weather App --
Enter city name: Jaipur
Weather Details
City: Jaipur
Temperature: 35C
Humidity: 42%
Conditions: clear sky

## Project Workflow
1. User enters a city name.
2. Program sends a request to OpenWeather API.
3. API returns weather data in JSON format.
4. Program extracts and display the required information.
5. Errors are handled appropriately. 
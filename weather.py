import requests

print("--- WEATHER APP STARTED ---")

while True:
    # 1. Ask for input inside the loop
    city_name = input("\nEnter a city name (or type 'quit' to exit): ")
    
    # 2. Check if the user wants to stop
    if city_name.lower() == 'quit':
        print("Goodbye!")
        break  # This breaks the loop and ends the program

    print(f"Looking for {city_name}...")

    # 3. The API Logic (Same as before)
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {"name": city_name, "count": 1, "language": "en", "format": "json"}

    try:
        geo_response = requests.get(geo_url, params=geo_params)
        
        if geo_response.status_code == 200 and "results" in geo_response.json():
            geo_data = geo_response.json()['results'][0]
            lat = geo_data['latitude']
            long = geo_data['longitude']
            country = geo_data.get('country', 'Unknown')
            
            print(f"Found: {city_name}, {country}")
            
            # Get Weather
            weather_url = "https://api.open-meteo.com/v1/forecast"
            weather_params = {"latitude": lat, "longitude": long, "current_weather": "true"}
            
            weather_response = requests.get(weather_url, params=weather_params)
            weather_data = weather_response.json()['current_weather']
            
            print(f"--> Temp: {weather_data['temperature']}°C")
            print(f"--> Wind: {weather_data['windspeed']} km/h")
        else:
            print("Error: City not found. Try again.")
            
    except Exception as e:
        print(f"Connection Error: {e}")
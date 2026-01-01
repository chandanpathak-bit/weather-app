import tkinter as tk
from tkinter import messagebox
import requests

def get_weather():
    # 1. Get the city name from the input box
    city = city_entry.get()
    
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return

    # 2. Connect to API (Same logic as before!)
    try:
        # Step A: Find Coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {"name": city, "count": 1, "language": "en", "format": "json"}
        geo_response = requests.get(geo_url, params=geo_params)
        
        if "results" in geo_response.json():
            geo_data = geo_response.json()['results'][0]
            lat = geo_data['latitude']
            long = geo_data['longitude']
            
            # Step B: Get Weather
            weather_url = "https://api.open-meteo.com/v1/forecast"
            weather_params = {"latitude": lat, "longitude": long, "current_weather": "true"}
            weather_response = requests.get(weather_url, params=weather_params)
            weather_data = weather_response.json()['current_weather']
            
            # 3. Update the UI Labels with the new data
            temp = weather_data['temperature']
            wind = weather_data['windspeed']
            
            result_label.config(text=f"{city.title()}\n{temp}°C", fg="black")
            details_label.config(text=f"Wind Speed: {wind} km/h")
        else:
            messagebox.showerror("Error", "City not found!")
            
    except Exception as e:
        messagebox.showerror("Error", f"Connection failed: {e}")

# --- GUI SETUP ---

# 1. Create the main window
root = tk.Tk()
root.title("My Weather App")
root.geometry("300x350")  # Width x Height

# 2. Add Widgets (Title, Input, Button, Results)
title_label = tk.Label(root, text="Weather Check", font=("Helvetica", 20, "bold"))
title_label.pack(pady=20)

city_entry = tk.Entry(root, font=("Helvetica", 14), justify='center')
city_entry.pack(pady=5)

search_button = tk.Button(root, text="Search", command=get_weather, font=("Helvetica", 12))
search_button.pack(pady=10)

# The big temperature number
result_label = tk.Label(root, text="", font=("Helvetica", 30, "bold"))
result_label.pack(pady=20)

# The smaller details below
details_label = tk.Label(root, text="", font=("Helvetica", 12))
details_label.pack(pady=5)

# 3. Start the App
root.mainloop()
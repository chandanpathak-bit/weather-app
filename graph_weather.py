import requests
import matplotlib.pyplot as plt # The standard alias for the plotting library

# 1. Define our cities with their coordinates
cities = [
    {"name": "London", "lat": 51.5074, "long": -0.1278},
    {"name": "New York", "lat": 40.7128, "long": -74.0060},
    {"name": "Tokyo", "lat": 35.6762, "long": 139.6503},
    {"name": "Mumbai", "lat": 19.0760, "long": 72.8777},
    {"name": "Sydney", "lat": -33.8688, "long": 151.2093}
]

names = []
temps = []

print("Gathering data for the graph...")

# 2. Loop through cities to get live temperatures
url = "https://api.open-meteo.com/v1/forecast"

for city in cities:
    parameters = {
        "latitude": city["lat"],
        "longitude": city["long"],
        "current_weather": "true"
    }
    
    response = requests.get(url, params=parameters)
    data = response.json()
    
    current_temp = data['current_weather']['temperature']
    
    # Add data to our lists for plotting
    names.append(city["name"])
    temps.append(current_temp)
    
    print(f"Got {city['name']}: {current_temp}°C")

# 3. Create the Bar Chart
print("Plotting graph...")

# Set the figure size (width, height)
plt.figure(figsize=(10, 6))

# Draw the bars (X axis = names, Y axis = temps)
colors = ['skyblue', 'orange', 'red', 'green', 'purple']
plt.bar(names, temps, color=colors)

# Add labels and title
plt.xlabel('Cities')
plt.ylabel('Temperature (°C)')
plt.title('Current Weather Comparison')

# Show the actual value on top of each bar
for i in range(len(names)):
    plt.text(i, temps[i] + 0.5, f"{temps[i]}°C", ha = 'center')

# 4. Display the window
plt.show()
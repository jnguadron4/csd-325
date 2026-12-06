# Name: Jonathan Guadron
# Date: December 6, 2026
# Assignment: Module 9.2 - APIs
# Purpose: Test the connection to the astronaut API.
# Source: https://www.dataquest.io/blog/api-in-python/
import json

import requests

# Request astronaut information and display the connection status.
response = requests.get(
    "http://api.open-notify.org/astros.json",
    timeout=30
)

print("Astronaut API connection test")
print("Status code:", response.status_code)

# Convert the API response into Python data.
astronaut_data = response.json()

# Display the response without formatting.
print("\nUnformatted astronaut data:")
print(astronaut_data)

# Display the response with indentation for easier reading.
print("\nFormatted astronaut data:")
print(json.dumps(astronaut_data, sort_keys=True, indent=4))
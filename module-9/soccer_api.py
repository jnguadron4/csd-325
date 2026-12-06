# Name: Jonathan Guadron
# Date: December 6, 2026
# Assignment: Module 9.2 - APIs
# Purpose: Retrieve soccer team information and display the response.
# Sources:
# https://www.thesportsdb.com/docs/api
# https://www.dataquest.io/blog/api-in-python/

import requests
import json

# Request Arsenal's team information.
response = requests.get(
    "https://www.thesportsdb.com/api/v1/json/123/searchteams.php",
    params={"t": "Arsenal"},
    timeout=30
)

print("Soccer API connection test")
print("Status code:", response.status_code)

# Display the response without formatting.
print("\nUnformatted soccer data:")
print(response.text)

# Format the response using the tutorial's approach.
soccer_data = response.json()

print("\nFormatted soccer data:")
print(json.dumps(soccer_data, sort_keys=True, indent=4))
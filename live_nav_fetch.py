import csv
import requests

url="https://api.mfapi.in/mf/125497"
response=requests.get(url)
response.raise_for_status()

parsed_data=response.json()
if parsed_data:
    headers = parsed_data[0].keys()
    with open("live_nav_data.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(parsed_data)
        

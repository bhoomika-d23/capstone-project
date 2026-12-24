
import requests
import pandas as pd
url = "https://api.mfapi.in/mf/125497"
response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    print("Fund Name:", data["meta"]["scheme_name"])
    nav_data = data["data"]
    df = pd.DataFrame(nav_data)
    df["nav"] = pd.to_numeric(df["nav"])
    df.to_csv("hdfc_top100_nav.csv", index=False)
    print("\nData fetched successfully!")
    print(df.head())
    print("\nTotal records:", len(df))
else:
    print("Error fetching data:", response.status_code)

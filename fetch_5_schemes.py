
import requests
import pandas as pd
import time
import os

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

os.makedirs("NAV_Data", exist_ok=True)

# 3. Function to fetch NAV data
def fetch_nav():

    print("\nFetching Mutual Fund NAV Data...")

    for scheme_name, scheme_code in schemes.items():

        url = f"https://api.mfapi.in/mf/{scheme_code}"

        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()

            data = response.json()

            # Extract NAV records
            nav_data = data["data"]

            # Convert into DataFrame
            df = pd.DataFrame(nav_data)

            # Convert NAV into numeric values
            df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

            # Save CSV file
            filename = f"NAV_Data/{scheme_name}.csv"

            df.to_csv(filename, index=False)

            print(f"{scheme_name}: Saved successfully")
            print(f"Total records: {len(df)}")

        except Exception as e:
            print(f"Error fetching {scheme_name}: {e}")

    print("\nNAV fetching completed!")


# 4. Fetch data every 60 minutes
while True:

    fetch_nav()

    print("\nNext update after 60 minutes...")

    time.sleep(60 * 60)

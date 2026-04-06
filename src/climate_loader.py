import pandas as pd
import requests

def load_climate(path):
    try:
        print("[INFO] Downloading climate data...")

        url = (
            "https://archive-api.open-meteo.com/v1/archive?"
            "latitude=-1.2921&longitude=36.8219"
            "&start_date=2020-01-01&end_date=2023-12-31"
            "&daily=temperature_2m_max"
        )

        r = requests.get(url, timeout=60)
        r.raise_for_status()

        data = r.json()

        df = pd.DataFrame(data["daily"])
        df.rename(columns={"time": "date"}, inplace=True)

        df.to_csv(path, index=False)

        print("[SUCCESS] Climate data saved")
        return df

    except Exception as e:
        print(f"[WARNING] Climate load failed: {e}")
        return None
from src.config import *
from src.data_loader import download_file
from src.raster_processing import clip_raster
from src.osm_loader import load_osm
from src.climate_loader import load_climate
from src.analysis import population_stats
from src.visualization import plot_population


def main():
    print("\n=== GEOSPATIAL PROJECT ===\n")

    # Step 1: Download population data
    download_file(WORLDPOP_URL, POP_FILE)

    # Step 2: Raster processing
    arr = clip_raster(POP_FILE, BBOX)

    if arr is None:
        print("[FATAL] Raster failed")
        return

    # Step 3: OSM
    osm = load_osm()

    # Step 4: Climate
    climate = load_climate(CLIMATE_FILE)

    # Step 5: Analysis
    print("[STEP 5] Running analysis...")
    stats = population_stats(arr)

    print("\nPopulation Stats:")
    print(stats)

    # 🔹 Population Histogram
    print("[STEP 5A] Creating population distribution chart...")

    import numpy as np
    import matplotlib.pyplot as plt

    flat = arr[~np.isnan(arr)]

    plt.figure(figsize=(8,5))
    plt.hist(flat, bins=100)
    plt.title("Population Distribution")
    plt.xlabel("People per 100m cell")
    plt.ylabel("Frequency")

    hist_path = f"{OUTPUT_DIR}/population_histogram.png"
    plt.savefig(hist_path)
    print(f"[SUCCESS] Saved → {hist_path}")

    plt.close()


    # Step 6: Visualization (Map)
    print("[STEP 6] Creating population map...")
    plot_population(arr, BBOX, OUTPUT_DIR)


    # 🔹 Climate Visualization
    print("[STEP 7] Creating climate trend graph...")

    if climate is not None:
        import pandas as pd

        climate["date"] = pd.to_datetime(climate["date"])

        plt.figure(figsize=(10,5))
        plt.plot(climate["date"], climate["temperature_2m_max"])

        plt.title("Temperature Trend — Nairobi")
        plt.xlabel("Year")
        plt.ylabel("Temperature (°C)")

        climate_path = f"{OUTPUT_DIR}/climate_trend.png"
        plt.savefig(climate_path)

        print(f"[SUCCESS] Saved → {climate_path}")

        plt.close()
    else:
        print("[WARNING] Climate data not available")


if __name__ == "__main__":
    main()
import matplotlib.pyplot as plt
import os

def plot_population(arr, bbox, output):
    try:
        os.makedirs(output, exist_ok=True)

        extent = [bbox["lon_min"], bbox["lon_max"],
                  bbox["lat_min"], bbox["lat_max"]]

        plt.figure(figsize=(8,6))
        plt.imshow(arr, extent=extent, cmap="hot")
        plt.colorbar(label="Population Density")
        plt.title("Nairobi Population Density Map")

        file_path = f"{output}/population.png"
        plt.savefig(file_path)

        print(f"[SUCCESS] Plot saved → {file_path}")

        plt.close()

    except Exception as e:
        print(f"[ERROR] Plot failed: {e}")
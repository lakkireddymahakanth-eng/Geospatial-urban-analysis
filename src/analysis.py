import numpy as np

def population_stats(arr):
    try:
        flat = arr[~np.isnan(arr)]

        stats = {
            "total_population": float(np.sum(flat)),
            "mean_density": float(np.mean(flat)),
            "max_density": float(np.max(flat)),
        }

        return stats

    except Exception as e:
        print(f"[ERROR] Analysis failed: {e}")
        return None
import requests
import os

def download_file(url, path):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)

        if os.path.exists(path):
            print("[INFO] Dataset already exists")
            return True

        print("[INFO] Downloading dataset...")
        r = requests.get(url, stream=True, timeout=120)
        r.raise_for_status()

        with open(path, "wb") as f:
            for chunk in r.iter_content(1024 * 1024):
                f.write(chunk)

        print("[SUCCESS] Download complete")
        return True

    except Exception as e:
        print(f"[ERROR] Download failed: {e}")
        return False
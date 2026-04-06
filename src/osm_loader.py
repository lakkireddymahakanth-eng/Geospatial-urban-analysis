def load_osm(place="Nairobi, Kenya"):
    try:
        import osmnx as ox

        print("[INFO] Downloading OSM data...")
        parks = ox.features_from_place(place, tags={"leisure": "park"})

        print(f"[SUCCESS] Parks loaded: {len(parks)}")
        return parks

    except Exception as e:
        print(f"[WARNING] OSM failed: {e}")
        return None
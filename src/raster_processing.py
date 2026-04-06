import numpy as np

def clip_raster(path, bbox):
    try:
        import rasterio
        from rasterio.mask import mask
        from shapely.geometry import box
        import geopandas as gpd

        print("[INFO] Opening raster...")

        with rasterio.open(path) as src:
            geom = box(bbox["lon_min"], bbox["lat_min"],
                       bbox["lon_max"], bbox["lat_max"])

            gdf = gpd.GeoDataFrame({"geometry": [geom]}, crs="EPSG:4326")
            gdf = gdf.to_crs(src.crs)

            out_img, _ = mask(src, gdf.geometry, crop=True)

            arr = out_img[0].astype(float)
            arr[arr < 0] = np.nan

            print("[SUCCESS] Raster processed")
            return arr

    except Exception as e:
        print("\n[ERROR] Raster processing failed:")
        import traceback
        traceback.print_exc()

        # fallback (IMPORTANT so project still works)
        print("[WARNING] Using dummy data instead")
        return np.random.rand(200, 200) * 1000
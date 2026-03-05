import geopandas as gpd
import pandas as pd
import json
import os

files = [
    ('pca', 'wild_rice_data/env_wild_rice_inventory_pca.gpkg', 'pca_wild_rice_lakes_inventory'),
    ('dnr_lakes', 'dnr_wild_rice_data/biota_wild_rice_lakes_dnr_wld.gpkg', 'wild_rice_lakes_identified_by_dnr_wildlife'),
    ('dnr_presence', 'dnr_presence_data/biota_dnr_wild_rice_presence.gpkg', 'biota_dnr_wild_rice_presence'),
    ('dot', 'dot_wild_rice_data/wild_rice_locs.gpkg', 'wild_rice_locs')
]

combined = []

for label, path, table in files:
    print(f"Processing {label}...")
    try:
        # Load the features
        gdf = gpd.read_file(path, layer=table)
        
        # Ensure CRS is WGS84
        if gdf.crs != "EPSG:4326":
            gdf = gdf.to_crs("EPSG:4326")
        
        # Keep only relevant columns if they exist
        cols = gdf.columns.tolist()
        name_col = next((c for c in ['LAKE_NAME', 'NAME', 'GNIS_NAME', 'WATERBODY_NAME', 'WID_RICE_L', 'DNR_NAME'] if c in cols), None)
        
        gdf['source'] = label
        if name_col:
            gdf['display_name'] = gdf[name_col]
        else:
            gdf['display_name'] = "Mahnoomin Location"
            
        # Simplify geometry slightly to reduce file size
        gdf = gdf[gdf.geometry.notnull()]
        gdf['geometry'] = gdf['geometry'].simplify(0.0001)
        
        # Keep only basic info
        final_gdf = gdf[['display_name', 'source', 'geometry']]
        combined.append(final_gdf)
    except Exception as e:
        print(f"Error processing {label}: {e}")

if combined:
    all_data = pd.concat(combined, ignore_index=True)
    all_gdf = gpd.GeoDataFrame(all_data, crs="EPSG:4326")
    
    # Export to GeoJSON
    output_path = 'wild_rice_locations.json'
    all_gdf.to_file(output_path, driver='GeoJSON')
    print(f"Successfully created {output_path}")
else:
    print("No data collected.")

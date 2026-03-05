import sqlite3
import os

datasets = {
    'pca': 'wild_rice_data/env_wild_rice_inventory_pca.gpkg',
    'dnr_lakes': 'dnr_wild_rice_data/biota_wild_rice_lakes_dnr_wld.gpkg',
    'dnr_presence': 'dnr_presence_data/biota_dnr_wild_rice_presence.gpkg',
    'dot': 'dot_wild_rice_data/wild_rice_locs.gpkg'
}

for name, path in datasets.items():
    print(f"\n--- Exploring {name} ({path}) ---")
    if not os.path.exists(path):
        print(f"File {path} not found")
        continue
    
    conn = sqlite3.connect(path)
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT table_name, data_type, identifier FROM gpkg_contents;")
        contents = cursor.fetchall()
        print("Contents:", contents)
    except Exception as e:
        print("Error:", e)
    conn.close()

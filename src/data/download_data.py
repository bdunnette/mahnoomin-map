import requests
import zipfile
import io
import os

datasets = [
    ('pca', 'https://resources.gisdata.mn.gov/pub/gdrs/data/pub/us_mn_state_pca/env_wild_rice_inventory_pca/gpkg_env_wild_rice_inventory_pca.zip', 'wild_rice_data'),
    ('dnr_lakes', 'https://resources.gisdata.mn.gov/pub/gdrs/data/pub/us_mn_state_dnr/biota_wild_rice_lakes_dnr_wld/gpkg_biota_wild_rice_lakes_dnr_wld.zip', 'dnr_wild_rice_data'),
    ('dnr_presence', 'https://resources.gisdata.mn.gov/pub/gdrs/data/pub/us_mn_state_dnr/biota_dnr_wild_rice_presence/gpkg_biota_dnr_wild_rice_presence.zip', 'dnr_presence_data'),
    ('dot', 'https://resources.gisdata.mn.gov/pub/gdrs/data/pub/us_mn_state_dot/wild_rice_locs/gpkg_wild_rice_locs.zip', 'dot_wild_rice_data')
]

# Get the directory of the current script
base_dir = os.path.dirname(os.path.abspath(__file__))

for name, url, folder in datasets:
    print(f"Downloading {name} from {url}...")
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        target_folder = os.path.join(base_dir, folder)
        os.makedirs(target_folder, exist_ok=True)
        
        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            z.extractall(target_folder)
        print(f"Successfully extracted {name} to {target_folder}")
    except Exception as e:
        print(f"Error downloading {name}: {e}")

print("All downloads complete.")

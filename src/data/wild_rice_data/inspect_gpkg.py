import sqlite3
import os

db_path = 'env_wild_rice_inventory_pca.gpkg'
if not os.path.exists(db_path):
    print(f"File {db_path} not found")
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables:", tables)

# Check gpkg_contents to see which table has the data
try:
    cursor.execute("SELECT table_name, data_type, identifier FROM gpkg_contents;")
    contents = cursor.fetchall()
    print("Contents:", contents)
except Exception as e:
    print("Error reading gpkg_contents:", e)

conn.close()

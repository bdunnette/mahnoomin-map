import sqlite3
import os

db = 'dnr_wild_rice_data/biota_wild_rice_lakes_dnr_wld.gpkg'
conn = sqlite3.connect(db)
cursor = conn.cursor()
cursor.execute("SELECT table_name FROM gpkg_contents;")
print(cursor.fetchall())
conn.close()

import json
import sys
import xml.etree.ElementTree as ET

""" Convertir un fitxer GPX a GeoJSON.
Es fa servir una eina per recorrer el fitxer GPX com un XML normal, i es crea manualment el GeoJSON.

Ús: python gpx-to-geojson.py input.gpx output.geojson
"""

def gpx_to_geojson(gpx_file):
    tree = ET.parse(gpx_file)
    root = tree.getroot()
    
    # Iterem sobre tots els punts del GPX, i afegim les coordenades a una llista
    coordinates = []
    for trkpt in root.findall('.//{http://www.topografix.com/GPX/1/1}trkpt'):
        lon = float(trkpt.get('lon'))
        lat = float(trkpt.get('lat'))
        coordinates.append([lon, lat])
    
    # Creem l'estructura del GeoJSON
    geojson = {
        "type": "FeatureCollection",
        "features": [{
            "type": "Feature",
            "geometry": {
                "type": "LineString",
                "coordinates": coordinates
            }
        }]
    }
    
    return json.dumps(geojson)

# Llegim els arguments de línia de comandes
gpx_file = sys.argv[1]
output_file = sys.argv[2]

# Convertim i escrivim el fitxer GeoJSON
result = gpx_to_geojson(gpx_file)
with open(output_file, 'w') as f:
    f.write(result)
#import packages
import requests
import pandas as pd
import polyline
import time
import geopandas as geo
import contextily as cx
import matplotlib.pyplot as plt

############GLOBAL VARS

#for scraping
BASE_URL_1 = "https://kubra.io/cluster-data/"
BASE_URL_2 = "/227de1f9-4adc-4fc9-98cb-dc2b847c0549/559b279d-e871-4d75-8e22-a3a91e89cbfd/public/cluster-1/"

# Current ID
FILE_TITLE = "03022320"

# How deep to generate tile keys
MAX_DEPTH = 3

# Request delay 
REQUEST_DELAY = 0.2



############SCRAPING FUNCTIONS
def generate_tiles(prefix="", depth=4):
    if depth == 0:
        return [prefix]
    
    tiles = []
    for d in ["0", "1", "2", "3"]:
        tiles += generate_tiles(prefix + d, depth - 1)
    return tiles

def fetch_tile(file_title, tile_id):
    filename = f"{file_title}{tile_id}.json"
    reverse_id = tile_id[::-1]
    url = BASE_URL_1 + reverse_id + BASE_URL_2 + filename
    print(url)
    
    try:
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            return r.json()
    except Exception:
        pass
    
    return None

def decode_json(all_data):
    rows = []
    for tile in all_data:
        for item in tile.get("file_data", []):
            desc = item.get("desc", {})
            
            # Decode geometry
            coords = []
            try:
                encoded_list = item.get("geom", {}).get("p", [])
                if encoded_list:
                    coords = polyline.decode(encoded_list[0])
            except Exception:
                pass
            
            lat, lon = (None, None)
            if coords:
                lat, lon = coords[0]
            
            rows.append({
                "id": item.get("id"),
                "n_outages": desc.get("n_out"),
                "customers": desc.get("cust_a", {}).get("val"),
                "lat": lat,
                "lon": lon,
                "start_time": desc.get("start_time"),
                "cause": (desc.get("cause") or {}).get("EN-US"),
                "cluster": desc.get("cluster"),
                "etr": desc.get("etr"),
            })
    return rows

def scrape_outages():
    # Generate tile IDs
    tile_ids = generate_tiles(depth=MAX_DEPTH)
    print(f"Generated {len(tile_ids)} candidate tiles")

    all_data = []

    for tile_id in tile_ids:
        data = fetch_tile(FILE_TITLE, tile_id)
        
        if data:
            print(f"Found: {tile_id}")
            all_data.append(data)
        
        time.sleep(REQUEST_DELAY)

    print(f"Fetched {len(all_data)} valid tiles")

    decoded = decode_json(all_data)

    print(len(decoded))
    if decoded:
        df = pd.DataFrame(decoded)
        df.to_csv("dte_outages.csv", index=False)
        print(f"Saved {len(df)} rows")
    else:
        raise Exception("No valid data found")


def analyze_outages():
    #load the csv file
    df = pd.read_csv("dte_outages.csv")
    
    outages = df['n_outages'].sum()
    customers_affected = df['customers'].sum()
    causes = df['cause'].value_counts()



    print("Outage summary...........")
    print("Total outages: ", outages)
    print("Customers affected: ", customers_affected)
    print("Causes of outages: ")
    print(causes)

    #convert to geopandas dataframe
    gdf = geo.GeoDataFrame(df, geometry=geo.points_from_xy(df.lon, df.lat))

    #plot with a basemap
    gdf = gdf.set_crs(epsg=4326)  # Set to WGS 84 before transforming
    gdf = gdf.to_crs(epsg=3857)    # Transform to Web Mercator for plotting
    fig, ax = plt.subplots(figsize=(10, 10))
    gdf.plot(ax=ax, column='customers', figsize=(10, 10), alpha=0.5, edgecolor='k', legend=True)
    cx.add_basemap(ax, crs=gdf.crs)

    #save plot to file
    fig.savefig("outage_map.png")

def main():
    # print("Begin scraping")
    # scrape_outages()
    print("Begin analysis")
    analyze_outages()

    print("All done!")


if __name__ == "__main__":
    main()

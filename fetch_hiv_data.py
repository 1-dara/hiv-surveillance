import requests
import pandas as pd
import time

african_countries = [
    "DZA", "AGO", "BEN", "BWA", "BFA", "BDI", "CPV", "CMR", "CAF", "TCD",
    "COM", "COG", "COD", "CIV", "DJI", "EGY", "GNQ", "ERI", "SWZ", "ETH",
    "GAB", "GMB", "GHA", "GIN", "GNB", "KEN", "LSO", "LBR", "LBY", "MDG",
    "MWI", "MLI", "MRT", "MUS", "MAR", "MOZ", "NAM", "NER", "NGA", "RWA",
    "STP", "SEN", "SYC", "SLE", "SOM", "ZAF", "SSD", "SDN", "TZA", "TGO",
    "TUN", "UGA", "ZMB", "ZWE"
]

indicators = {
    "HIV_0000000001": "People Living with HIV",
    "HIV_0000000020": "New HIV Infections",
    "HIV_0000000024": "AIDS-Related Deaths"
}

all_rows = []

for code, name in indicators.items():
    print(f"Fetching {name}...")
    url = f"https://ghoapi.azureedge.net/api/{code}"
    skip = 0
    page_size = 1000
    total_for_indicator = 0
    
    while True:
        params = {
            "$filter": "TimeDim ge 2000",
            "$top": page_size,
            "$skip": skip
        }
        r = requests.get(url, params=params)
        
        if r.status_code != 200:
            print(f"  Error {r.status_code} at skip {skip}, stopping.")
            break
        
        data = r.json().get("value", [])
        if not data:
            break
        
        for row in data:
            if row.get("SpatialDim") in african_countries:
                all_rows.append({
                    "country_code": row.get("SpatialDim"),
                    "year": row.get("TimeDim"),
                    "indicator": name,
                    "value": row.get("NumericValue")
                })
        
        total_for_indicator += len(data)
        skip += page_size
        print(f"  Page fetched, total so far: {total_for_indicator}")
        time.sleep(0.3)
    
    print(f"  {name} complete.")

df = pd.DataFrame(all_rows)
if len(df) == 0:
    print("No data collected. Check the API manually.")
else:
    df = df.dropna(subset=["value"])
    df.to_csv("hiv_data.csv", index=False)
    print(f"\nSaved {len(df)} rows to hiv_data.csv")
    print(df.head())
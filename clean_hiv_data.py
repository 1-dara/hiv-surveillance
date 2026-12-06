import pandas as pd

df = pd.read_csv("hiv_data.csv")

# 1. Map ISO3 codes to country names
country_names = {
    "DZA": "Algeria", "AGO": "Angola", "BEN": "Benin", "BWA": "Botswana",
    "BFA": "Burkina Faso", "BDI": "Burundi", "CPV": "Cape Verde", "CMR": "Cameroon",
    "CAF": "Central African Republic", "TCD": "Chad", "COM": "Comoros",
    "COG": "Congo", "COD": "DR Congo", "CIV": "Cote d'Ivoire", "DJI": "Djibouti",
    "EGY": "Egypt", "GNQ": "Equatorial Guinea", "ERI": "Eritrea", "SWZ": "Eswatini",
    "ETH": "Ethiopia", "GAB": "Gabon", "GMB": "Gambia", "GHA": "Ghana",
    "GIN": "Guinea", "GNB": "Guinea-Bissau", "KEN": "Kenya", "LSO": "Lesotho",
    "LBR": "Liberia", "LBY": "Libya", "MDG": "Madagascar", "MWI": "Malawi",
    "MLI": "Mali", "MRT": "Mauritania", "MUS": "Mauritius", "MAR": "Morocco",
    "MOZ": "Mozambique", "NAM": "Namibia", "NER": "Niger", "NGA": "Nigeria",
    "RWA": "Rwanda", "STP": "Sao Tome and Principe", "SEN": "Senegal",
    "SYC": "Seychelles", "SLE": "Sierra Leone", "SOM": "Somalia",
    "ZAF": "South Africa", "SSD": "South Sudan", "SDN": "Sudan",
    "TZA": "Tanzania", "TGO": "Togo", "TUN": "Tunisia", "UGA": "Uganda",
    "ZMB": "Zambia", "ZWE": "Zimbabwe"
}

df["country"] = df["country_code"].map(country_names)

# 2. Drop any rows where the country didn't map (aggregates like "AFR")
df = df.dropna(subset=["country"])

# 3. Pivot: one column per indicator
df_pivot = df.pivot_table(
    index=["country", "year"],
    columns="indicator",
    values="value",
    aggfunc="first"
).reset_index()

# 4. Rename columns to clean names
df_pivot.columns.name = None
df_pivot = df_pivot.rename(columns={
    "People Living with HIV": "people_living_with_hiv",
    "New HIV Infections": "new_infections",
    "AIDS-Related Deaths": "aids_deaths"
})

# 5. Sort by country and year
df_pivot = df_pivot.sort_values(["country", "year"]).reset_index(drop=True)

# 6. Save
df_pivot.to_csv("hiv_data_clean.csv", index=False)

print(f"Rows: {len(df_pivot)}")
print(f"Countries: {df_pivot['country'].nunique()}")
print(f"Years: {df_pivot['year'].min()} to {df_pivot['year'].max()}")
print("\nFirst 5 rows:")
print(df_pivot.head())
print("\nMissing values per column:")
print(df_pivot.isnull().sum())

# HIV Surveillance Dashboard: Africa

**Tools:** Python (requests, pandas), WHO GHO API, PostgreSQL, Tableau Public
**Data Source:** WHO Global Health Observatory API (OData v4)

## What This Project Demonstrates
This is an end-to-end public health surveillance pipeline: API ingestion, data cleaning, SQL analysis, and interactive visualisation. It proves I can:
- Integrate with a public health data API (WHO GHO)
- Handle pagination, ISO3 country codes, and missing data
- Store and query surveillance data in PostgreSQL
- Build a multi-chart Tableau dashboard with KPIs, trends, and geographic comparisons

## The Data Pipeline
1. **`fetch_hiv_data.py`** queries the WHO GHO API for three HIV indicators across all 54 African countries from 2000 to 2025. It paginates through the API in 1,000-row batches.
2. **`clean_hiv_data.py`** maps ISO3 codes to country names, pivots the indicators into columns, and saves `hiv_data_clean.csv`.
3. **PostgreSQL** stores the cleaned data in the `hiv_surveillance` table (1,326 rows).
4. **SQL analysis** (in the README below) answers the surveillance questions.
5. **Tableau Public** visualises the results.

## The Dashboard
[View the Live Dashboard](https://public.tableau.com/views/HIVSurveillanceDashboardAfrica/Dashboard1)

The dashboard contains:
- **KPI Cards:** Total people living with HIV (26 million), AIDS-related deaths (2,311), new infections (3,700) — all as of 2025.
- **Continental Trend Line:** HIV burden across Africa rising steadily from 2000 to 2025.
- **Top Countries Bar Chart:** South Africa, Nigeria, Mozambique, Kenya, Zimbabwe.
- **Country Treemap:** Proportional view of HIV burden by country in 2025.

## SQL Analysis Findings
- **Highest burden:** South Africa (7.6M), Mozambique (2.5M), Nigeria (2.0M).
- **Continental trend:** People living with HIV rose from 18.3M (2000) to 26M (2025). AIDS deaths rose from 10 (2000) to 2,311 (2025).
- **Fastest decline in new infections:** Niger (-18.3%), Mauritius (-12.0%), Mali (-11.5%).
- **Nigeria's trajectory:** 1.4M PLHIV in 2000 → 2.0M in 2025, a 43% increase over 25 years.

## Data Quality Note
- `new_infections` has 564 missing values (43% of rows), because the WHO model only estimates new infections for countries with sufficient surveillance data.
- `aids_deaths` has 80 missing values, mostly small countries.
- **Important:** The WHO indicator units are not uniform across indicators. The dashboard labels each metric separately to avoid misleading comparisons.

## How to Replicate
1. Run `fetch_hiv_data.py` (requires `requests`, `pandas`).
2. Run `clean_hiv_data.py` to produce `hiv_data_clean.csv`.
3. Create the PostgreSQL table with the schema in this README.
4. Load the CSV with `\copy`.
5. Run the SQL queries (included in this repo).
6. Connect Tableau Public to the CSV and build the dashboard.

## Repository Contents
- `fetch_hiv_data.py` — WHO API ingestion with pagination
- `clean_hiv_data.py` — ISO3 mapping, pivoting, and export
- `hiv_data_clean.csv` — cleaned dataset (1,326 rows)
- `queries.sql` — SQL analysis queries used for the findings
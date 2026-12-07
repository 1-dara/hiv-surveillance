-- ============================================================
-- HIV Surveillance Analysis Queries
-- Database: PostgreSQL, table: hiv_surveillance (1,326 rows)
-- Data source: WHO Global Health Observatory API
-- ============================================================

-- Query 1: Top 10 countries by HIV burden (most recent year)
-- Answers: Which countries carry the heaviest HIV burden?
SELECT country, year, people_living_with_hiv, aids_deaths
FROM hiv_surveillance
WHERE year = (SELECT MAX(year) FROM hiv_surveillance)
ORDER BY people_living_with_hiv DESC
LIMIT 10;

-- Query 2: Continental trend over time
-- Answers: Is the epidemic growing or shrinking across Africa?
SELECT year,
       SUM(people_living_with_hiv) AS total_plhiv,
       SUM(new_infections) AS total_new_infections,
       SUM(aids_deaths) AS total_aids_deaths
FROM hiv_surveillance
GROUP BY year
ORDER BY year;

-- Query 3: Highest death rate relative to burden
-- Answers: Which countries have the highest AIDS death rate per PLHIV?
SELECT country,
       year,
       people_living_with_hiv,
       aids_deaths,
       ROUND((aids_deaths / people_living_with_hiv) * 100, 2) AS death_rate_pct
FROM hiv_surveillance
WHERE year = (SELECT MAX(year) FROM hiv_surveillance)
  AND people_living_with_hiv > 0
ORDER BY death_rate_pct DESC
LIMIT 10;

-- Query 4: Year-over-year change in new infections
-- Answers: Which countries are reducing new infections fastest?
WITH yearly AS (
    SELECT country, year, new_infections,
           LAG(new_infections) OVER (PARTITION BY country ORDER BY year) AS prev_year
    FROM hiv_surveillance
    WHERE new_infections IS NOT NULL
)
SELECT country, year, new_infections, prev_year,
       ROUND(((new_infections - prev_year) / prev_year) * 100, 2) AS pct_change
FROM yearly
WHERE prev_year IS NOT NULL
  AND year = (SELECT MAX(year) FROM hiv_surveillance)
ORDER BY pct_change ASC
LIMIT 10;

-- Query 5: Nigeria's 25-year trajectory
-- Answers: How has Nigeria's HIV burden changed from 2000 to 2025?
SELECT year, people_living_with_hiv, new_infections, aids_deaths
FROM hiv_surveillance
WHERE country = 'Nigeria'
ORDER BY year;
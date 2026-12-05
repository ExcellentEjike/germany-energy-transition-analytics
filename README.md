# Germany's Energy Transition Analytics (2023–2024)

**ReDI Data Analytics Intermediate — Individual Capstone Project**

## Project Overview

This project examines the relationships between renewable electricity generation, electricity demand and day-ahead wholesale electricity prices in Germany during 2023 and 2024.

**Business problem:** Increasing renewable penetration changes the balance between electricity supply and demand. Understanding historical generation, demand and price patterns can support energy procurement, flexible electricity consumption and the assessment of energy storage opportunities.

## Business Questions

1. How did renewable electricity generation evolve between 2023 and 2024?
2. How do electricity demand and wholesale prices vary over time?
3. How is renewable generation associated with electricity prices, including negative-price hours?

## Data Sources and Coverage

Both datasets were acquired through the [Fraunhofer ISE
Energy-Charts API](https://api.energy-charts.info/).

- **Electricity generation:** `/v2/public_power`, country `de`.
- **Day-ahead electricity prices:** `/v2/price`, bidding zone `DE-LU`.

Data attribution: Energy-Charts.info (Fraunhofer ISE).
Day-ahead price data originate from Bundesnetzagentur
([SMARD.de](https://www.smard.de/)).

Data licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

| Dataset | Resolution | Observations | Local coverage |
| --- | --- | ---: | --- |
| `germany_power_2023_2024.csv` | 15 minutes | 70,176 | 2023–2024 |
| `germany_price_2023_2024.csv` | Hourly | 17,544 | 2023–2024 |

The generation data include wind and solar power, electricity demand, residual load and renewable shares. The price data contain timestamps and day-ahead wholesale electricity prices.

The acquisition scripts in `src/` provide the technical reference for the source endpoints and query parameters. Power is analyzed in MW and prices in EUR/MWh. Timestamps are standardized to `Europe/Berlin`.

## Methodology

1. **Data acquisition:** Retrieve electricity generation and price datasets using Python scripts.
2. **Data quality assessment:** Inspect data types, missing values, duplicate records and temporal completeness.
3. **Data cleaning and feature engineering:** Treat missing nuclear generation values after the April 2023 phase-out as zero, standardize timestamps, derive calendar features and calculate total wind generation.
4. **Data integration:** Aggregate 15-minute power observations to hourly means and merge with hourly prices using a one-to-one timestamp join. The integrated dataset contains 17,544 hourly observations with no missing values or duplicate timestamps.
5. **Exploratory analysis:** Compare annual and monthly generation and price trends, examine hourly demand and price patterns, and calculate Pearson correlations.
6. **SQL analysis:** Use DuckDB to compare negative and non-negative price hours, renewable shares and residual load by year.

## Key Findings

| Indicator | 2023 | 2024 | Change |
| --- | ---: | ---: | ---: |
| Average wind generation (MW) | 15,917.24 | 15,519.58 | −2.50% |
| Average solar generation (MW) | 6,153.78 | 6,797.23 | +10.46% |
| Average electricity demand (MW) | 52,326.68 | 52,994.40 | +1.28% |
| Mean renewable share of generation (%) | 58.56 | 61.21 | +2.65 percentage points |
| Mean day-ahead price (EUR/MWh) | 95.18 | 78.51 | −17.51% |
| Hourly price standard deviation (EUR/MWh) | 47.58 | 52.73 | +10.82% |
| Negative-price hours | 301 | 457 | +51.83% |

- The highest average electricity prices occurred at 19:00 in both years. The lowest average prices occurred at 14:00 in 2023 and 13:00 in 2024.
- Residual load had a strong positive correlation with day-ahead prices (Pearson r = 0.811).
- Renewable share of load had a strong negative correlation with day-ahead prices (Pearson r = −0.761).
- Negative-price hours were associated with higher renewable shares and lower residual load.

## Business Recommendations

- **Electricity consumers:** Evaluate shifting flexible consumption towards historically lower-price hours.
- **Energy procurement teams:** Monitor residual load and renewable penetration as potential indicators of wholesale price exposure.
- **Energy storage operators:** Assess opportunities arising from recurring differences between afternoon and evening electricity prices.

These recommendations identify potential applications; actual savings and storage profitability have not been quantified.

## Project Structure

```text
germany-energy-transition-analytics/
├── data/
│   ├── germany_power_2023_2024.csv
│   └── germany_price_2023_2024.csv
├── figures/
├── notebooks/
│   └── energy_transition_analysis.ipynb
├── presentation/
├── sql/
│   └── energy_analysis.sql
├── src/
│   ├── fetch_energy_data.py
│   └── fetch_price_data.py
├── .gitignore
├── README.md
└── requirements.txt
```

The CSV files are local analysis inputs and can be generated using the acquisition scripts. The completed SQL analysis and visualizations are available within the notebook.

## Technology Stack

- Python 3.12
- Pandas 2.2.2 — data preparation and analysis
- Matplotlib — visualization
- DuckDB 0.10.2 — SQL analysis
- Jupyter Notebook and VS Code — development and reporting
- Git and GitHub — version control and project documentation

## Quick Start

The following commands are for Windows PowerShell.

```powershell
git clone https://github.com/ExcellentEjike/germany-energy-transition-analytics.git
cd germany-energy-transition-analytics

python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

If the two CSV files are not already available in `data/`, run the acquisition scripts from the project root:

```powershell
.\.venv\Scripts\python.exe src/fetch_energy_data.py
.\.venv\Scripts\python.exe src/fetch_price_data.py
```

Open [the analysis notebook](notebooks/energy_transition_analysis.ipynb) in VS Code or Jupyter, select the project's `.venv` Python kernel and run all cells sequentially.

## Limitations

- The analysis covers only 2023 and 2024.
- Reported renewable shares are averages of the supplied percentage observations, not ratios recalculated from annual energy totals.
- Hourly prices are averaged without consumption weighting.
- Correlations are descriptive associations and do not establish causality or validated forecasting performance.
- Hourly integration follows the interval-start timestamp convention
  documented by the Energy-Charts API.
- Generation data cover Germany, while electricity prices represent
  the Germany–Luxembourg bidding zone (DE-LU).
- Historical price patterns do not guarantee future market outcomes.

## Conclusion

Germany's electricity market experienced increasing renewable penetration, declining average day-ahead wholesale prices and increasing hourly price variability between 2023 and 2024. The results highlight the relevance of flexible electricity consumption, energy storage assessment and price risk management during the energy transition.

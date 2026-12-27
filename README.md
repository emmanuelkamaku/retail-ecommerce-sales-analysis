# Market Analyst Portfolio | US E-commerce Growth Case Study

## Project overview
A synthetic 2024 e-commerce market-analysis case study demonstrating how market, customer, sales, competitor and campaign data can be converted into commercial recommendations for product strategy, pricing and marketing investment.

**Important:** This is a portfolio simulation. The retailer, customers, transactions, competitor observations and marketing figures are synthetic. Do not present this as a real client engagement or verified market research.

## Job-description alignment

| Market Analyst requirement | Evidence in this project |
|---|---|
| Gather, clean and analyse internal/external data | Multi-table workbook; clean/raw tabs; Python data preparation; documented data limitations |
| Competitor activity, market share, pricing and positioning | Competitor price index, promotions, shipping and ratings comparison; market-share data gap explicitly identified |
| Surveys, segmentation and funnel/campaign analysis | Customer segmentation and repeat-buyer analysis; campaign efficiency; survey plan and questionnaire (no fabricated survey responses) |
| Dashboards, reports and presentations | Executive Excel dashboard, charts and management report |
| Forecast demand, revenue and ROI | Monthly trend analysis and directional planning guidance; campaign ROAS and CPA; forecast limitations explained |

## Headline metrics
The workbook and report calculate merchandise revenue, non-cancelled orders, average order value, gross profit proxy, gross margin proxy, repeat-buyer rate, late-delivery incidence, customer satisfaction, category economics and campaign efficiency. Refer to the report and dashboard for exact values.

## Technology
- Excel: analysis workbook and executive dashboard
- SQL: SQLite queries for category economics, monthly trends, customer repeat purchase, regional performance, competitor positioning and campaign efficiency
- Python: pandas, sqlite3 and matplotlib for reproducible analysis and visualisations

## Reproduce the analysis
1. Install Python 3.10+.
2. Install packages: `pip install pandas openpyxl matplotlib`
3. Run: `python market_analysis.py`
4. Review the `outputs/` folder for CSVs, an Excel output workbook and charts.

The runner imports the prepared source tables from `Market_Analysis_Workbook.xlsx` into SQLite and executes the documented analysis. The workbook preserves deliberately messy `Raw_*` extracts alongside prepared analysis tabs; the Python script starts from the prepared tabs rather than claiming to automate the raw-to-clean preparation.

## Key commercial conclusions
- Manage category growth using revenue, gross profit proxy, margin and returns together—not sales volume alone.
- Treat delivery reliability as a customer-experience and repeat-purchase lever.
- Use campaign ROAS as a screening metric only until attribution and incremental impact are validated.
- Validate competitor observations through dated, reliable external sources before making pricing moves.
- Do not claim market share without an independently sourced market denominator.
- Run a structured customer survey and compare stated preferences with observed behaviour.

## Data and methodology caveats
- Revenue is based on order-item net sales and excludes cancelled orders.
- Gross profit proxy excludes fulfilment, payment processing, marketing, overhead and other operating costs.
- Campaign attributed revenue is not reconciled to order-level transactions; ROAS is directional.
- Competitor data is illustrative, not verified market intelligence.
- Demand trend is based on one synthetic year and is not a robust multi-year forecast.
- Repeat-buyer rate is not long-term cohort retention or churn.
- Survey responses were not fabricated; the project includes a proposed research instrument.

## Files
- `Market_Analysis_Workbook.xlsx` — source tables and executive dashboard
- `Executive_Market_Analysis_Report.docx` — management report and recommendations
- `market_analysis_queries.sql` — SQL query library
- `market_analysis.py` — reproducible Python + SQLite workflow
- `SQL_Query_Results.xlsx` — query output snapshots
- `Customer_Survey_Research_Plan.md` — proposed research design and survey questions
- `outputs/` — generated CSV results, an Excel results workbook and chart exports
- `market_analysis_demo.sqlite` — SQLite database created by the Python workflow
- `market_analysis_demo.sqlite` — SQLite database snapshot for inspection

## Professional positioning
This case study demonstrates structured commercial thinking, analytical methods and decision communication. It is not evidence of actual market share measurement, real competitor research, live campaign optimisation or a production forecast.

## Demand forecast
The Python workflow creates a three-month linear-trend baseline from the 12 synthetic monthly observations. It is a directional demonstration only: one year of synthetic data is insufficient to validate seasonality or forecast accuracy. A production forecast should use multiple years, back-testing, promotion calendars, stock availability and confidence intervals.

Customer segmentation includes acquisition-channel comparisons of purchasing customers, orders, revenue per customer and repeat-buyer rate. Campaign CTR and conversion measures support a directional channel-funnel comparison, while the project avoids claiming a full website funnel because session and checkout-step event data are not available.

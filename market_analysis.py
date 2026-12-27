"""
Market Analyst Portfolio - reproducible SQL + Python workflow.
Run: python market_analysis.py
Requirements: pandas, openpyxl, matplotlib
The script loads the cleaned workbook into SQLite, runs the SQL queries, exports results,
and saves visualisations. All source data is synthetic.
"""
from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
WORKBOOK = ROOT / "Market_Analysis_Workbook.xlsx"
DB = ROOT / "market_analysis_demo.sqlite"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

tables = ["products","customers","orders","order_items","customer_interactions",
          "returns","marketing_campaigns","competitor_market","inventory_monthly"]
con = sqlite3.connect(DB)
for table in tables:
    df = pd.read_excel(WORKBOOK, sheet_name=table.title().replace("_","_"))
    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            df[col] = df[col].dt.strftime("%Y-%m-%d")
    df.to_sql(table, con, index=False, if_exists="replace")

queries = {
"category_economics": """SELECT oi.Category, ROUND(SUM(oi.Line_Net_Sales_USD),2) Revenue_USD,
ROUND(SUM(oi.Line_Net_Sales_USD-oi.Line_Cost_USD),2) Gross_Profit_Proxy_USD,
ROUND(100.0*SUM(oi.Line_Net_Sales_USD-oi.Line_Cost_USD)/NULLIF(SUM(oi.Line_Net_Sales_USD),0),1) Gross_Margin_Proxy_Pct
FROM order_items oi JOIN orders o ON o.Order_ID=oi.Order_ID
WHERE LOWER(o.Order_Status)<>'cancelled' GROUP BY oi.Category ORDER BY Revenue_USD DESC""",
"monthly_revenue": """SELECT strftime('%Y-%m',o.Order_Date) Month,
ROUND(SUM(oi.Line_Net_Sales_USD),2) Revenue_USD FROM orders o
JOIN order_items oi ON oi.Order_ID=o.Order_ID WHERE LOWER(o.Order_Status)<>'cancelled'
GROUP BY Month ORDER BY Month""",
"customer_repeat": """WITH x AS (SELECT Customer_ID,COUNT(DISTINCT Order_ID) n FROM orders
WHERE LOWER(Order_Status)<>'cancelled' GROUP BY Customer_ID)
SELECT COUNT(*) Purchasing_Customers,SUM(CASE WHEN n>1 THEN 1 ELSE 0 END) Repeat_Customers,
ROUND(100.0*SUM(CASE WHEN n>1 THEN 1 ELSE 0 END)/COUNT(*),1) Repeat_Buyer_Rate_Pct FROM x""",
"regional_performance": """SELECT o.Region,COUNT(DISTINCT o.Order_ID) Orders,
ROUND(SUM(oi.Line_Net_Sales_USD),2) Revenue_USD,
ROUND(SUM(oi.Line_Net_Sales_USD)/COUNT(DISTINCT o.Order_ID),2) AOV_USD
FROM orders o JOIN order_items oi ON oi.Order_ID=o.Order_ID
WHERE LOWER(o.Order_Status)<>'cancelled' GROUP BY o.Region ORDER BY Revenue_USD DESC""",
"campaign_efficiency": """SELECT Marketing_Channel,ROUND(SUM(Spend_USD),2) Spend_USD,
ROUND(SUM(Attributed_Revenue_USD),2) Attributed_Revenue_USD,
ROUND(SUM(Attributed_Revenue_USD)/NULLIF(SUM(Spend_USD),0),2) ROAS,
SUM(Attributed_Orders) Attributed_Orders FROM marketing_campaigns
GROUP BY Marketing_Channel ORDER BY ROAS DESC""",
"acquisition_segmentation": """WITH customer_value AS (
SELECT c.Customer_ID,c.Acquisition_Channel,COUNT(DISTINCT o.Order_ID) order_count,
SUM(oi.Line_Net_Sales_USD) revenue_usd FROM customers c
JOIN orders o ON o.Customer_ID=c.Customer_ID JOIN order_items oi ON oi.Order_ID=o.Order_ID
WHERE LOWER(o.Order_Status)<>'cancelled' GROUP BY c.Customer_ID,c.Acquisition_Channel)
SELECT Acquisition_Channel,COUNT(*) Purchasing_Customers,SUM(order_count) Orders,
ROUND(SUM(revenue_usd),2) Revenue_USD,ROUND(AVG(revenue_usd),2) Revenue_Per_Customer_USD,
ROUND(100.0*SUM(CASE WHEN order_count>1 THEN 1 ELSE 0 END)/COUNT(*),1) Repeat_Buyer_Rate_Pct
FROM customer_value GROUP BY Acquisition_Channel ORDER BY Revenue_USD DESC""",
"competitor_position": """SELECT Competitor_Name,
ROUND(AVG(Competitor_Price_Index_vs_Our_Avg),3) Price_Index,
ROUND(AVG(Promo_Discount_Pct),1) Avg_Discount_Pct,
ROUND(AVG(Estimated_Shipping_Days),1) Shipping_Days,
ROUND(AVG(Average_Review_Rating),2) Review_Rating
FROM competitor_market GROUP BY Competitor_Name ORDER BY Review_Rating DESC"""
}
results = {}
for name, query in queries.items():
    results[name] = pd.read_sql_query(query, con)
    results[name].to_csv(OUT / f"{name}.csv", index=False)
with pd.ExcelWriter(OUT / "sql_analysis_outputs.xlsx", engine="openpyxl") as writer:
    for name, df in results.items():
        df.to_excel(writer, sheet_name=name[:31], index=False)

# Charts (default matplotlib styling; no custom colour palette)
cat = results["category_economics"].sort_values("Revenue_USD", ascending=True)
plt.figure(figsize=(9,5))
plt.barh(cat["Category"], cat["Revenue_USD"])
plt.xlabel("Merchandise revenue (USD)")
plt.title("Revenue by product category")
plt.tight_layout()
plt.savefig(OUT/"revenue_by_category.png", dpi=180)
plt.close()

m = results["monthly_revenue"]
plt.figure(figsize=(9,5))
plt.plot(m["Month"], m["Revenue_USD"], marker="o")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Merchandise revenue (USD)")
plt.title("Monthly revenue trend")
plt.tight_layout()
plt.savefig(OUT/"monthly_revenue_trend.png", dpi=180)
plt.close()

c = results["campaign_efficiency"].sort_values("ROAS", ascending=True)
plt.figure(figsize=(9,5))
plt.barh(c["Marketing_Channel"], c["ROAS"])
plt.xlabel("Attributed ROAS (directional)")
plt.title("Campaign channel efficiency")
plt.tight_layout()
plt.savefig(OUT/"campaign_roas_by_channel.png", dpi=180)
plt.close()


# Directional baseline forecast: linear trend on 12 monthly revenue observations.
# This is an illustrative planning baseline, not a validated forecast.
monthly = results["monthly_revenue"].copy()
monthly["Month_Index"] = range(1, len(monthly) + 1)
if len(monthly) >= 6:
    slope, intercept = __import__("numpy").polyfit(monthly["Month_Index"], monthly["Revenue_USD"], 1)
    future_idx = range(len(monthly) + 1, len(monthly) + 4)
    future_months = pd.date_range(pd.to_datetime(monthly["Month"].iloc[-1]) + pd.offsets.MonthBegin(1), periods=3, freq="MS")
    forecast = pd.DataFrame({
        "Month": future_months.strftime("%Y-%m"),
        "Baseline_Forecast_Revenue_USD": [max(0, slope*i + intercept) for i in future_idx]
    })
    forecast.to_csv(OUT / "directional_revenue_forecast.csv", index=False)
    with pd.ExcelWriter(OUT / "sql_analysis_outputs.xlsx", engine="openpyxl") as writer:
        for name, frame in results.items():
            frame.to_excel(writer, sheet_name=name[:31], index=False)
        forecast.to_excel(writer, sheet_name="directional_forecast", index=False)
    plt.figure(figsize=(9,5))
    plt.plot(monthly["Month"], monthly["Revenue_USD"], marker="o", label="Observed synthetic 2024")
    plt.plot(forecast["Month"], forecast["Baseline_Forecast_Revenue_USD"], marker="o", linestyle="--", label="3-month trend baseline")
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("Merchandise revenue (USD)")
    plt.title("Directional revenue baseline forecast")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "directional_revenue_forecast.png", dpi=180)
    plt.close()

con.close()
print('Forecast outputs added: directional_revenue_forecast.csv and chart.')

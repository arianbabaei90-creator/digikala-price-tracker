# Digikala Price Tracker & Report Generator 📱📉

An automated data pipeline that tracks smartphone prices on Digikala, stores historical data, and generates actionable insights via Excel dashboards.

## ✨ Features
- **Automated Scraping:** Fetches product data using Digikala's internal JSON API (bypassing messy HTML parsing).
- **Historical Tracking:** Stores every price change in a PostgreSQL database, allowing for time-series analysis.
- **Smart Data Cleaning:** Uses Regex to extract phone models and storage capacities (e.g., "Galaxy S24 Ultra", "256GB") from long Persian titles.
- **Advanced Reporting:** Generates a multi-sheet Excel file including:
  - *Summary:* Total products, number of price drops/increases.
  - *Important Changes:* Only products with >2% price fluctuation.
  - *Model Analysis:* Average, min, and max prices grouped by phone model.

## 🛠 Tech Stack
- **Python** (Requests, Pandas, SQLAlchemy)
- **PostgreSQL** (For reliable data storage and query performance)
- **SQL:** Utilizes `ROW_NUMBER()` and CTEs to efficiently compare today's price with yesterday's.
- **OpenPyXL:** For generating styled Excel reports.

## 💻 Usage
1. Configure your database URL in the config.
2. Run `python scraper.py` to fetch the latest data (can be scheduled via Cron).
3. Run `python report.py` to generate the Excel report.
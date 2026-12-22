# Task 4: Sales Dashboard

## Objective
An interactive dashboard that helps a business see its sales, profit and growth.

## Dataset
Sample Superstore (9,994 order lines, 2019-2022), a public sales dataset.
Downloaded from the GitHub repo `nileshely/SuperStore-Dataset-2019-2022`.

## Files
- `data/` - raw and cleaned data
- `prepare_data.py` - cleans the data and builds the web dashboard
- `dashboard.html` - interactive dashboard (open in any browser)
- `powerbi/` - colour theme and DAX measures for Power BI
- `Sales_Dashboard_Summary.pptx` - summary slides (made with `make_ppt.py`)
- `screenshots/` - dashboard pages

## Dashboard features
- Cards: total sales, profit, margin, orders, yearly sales growth
- Filters: year, region, category, segment
- Monthly time series of sales and profit
- Menu with Overview, Products and Regions pages
- Same blue and orange colour theme everywhere

## Main findings
- Sales grew 20.4% in 2022 compared with 2021
- West is the most profitable region
- Tables and Bookcases are making a loss
- Order lines with more than 20% discount lost money overall

# Superstore Sales Dashboard

Created an interactive sales dashboard using Power BI.

**Features:**
- Sales, profit, profit margin, orders and sales growth KPIs.
- Monthly sales and profit trend analysis.
- Sales analysis by segment and category.
- Profit analysis by sub-category and region.
- Interactive Year, Region, Category and Segment slicers.
- Synchronized filters and page navigation.

**Tools Used:** Power BI, DAX, CSV.

**Dashboard Pages:** Overview, Products, Regions.

## How to run
    pip install pandas python-pptx
    python prepare_data.py
    python make_ppt.py

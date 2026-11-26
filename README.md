# Sales & Revenue Analysis Dashboard

A beginner-friendly sales analytics project with an interactive Streamlit dashboard and a Power BI-ready Excel/CSV dataset.

## Project contents
- `app.py` — interactive dashboard with date, region, category and segment filters.
- `data/sales_data.csv` — 700 sample sales records.
- `data/sales_data.xlsx` — Excel workbook with Sales Data and Data Dictionary sheets.
- `powerbi/DAX_Measures.txt` — ready-to-copy DAX measures.
- `powerbi/PowerBI_Build_Guide.md` — instructions to create the report in Power BI Desktop.
- `requirements.txt` — Python dependencies.

## Run the dashboard on Windows
1. Install Python 3.10 or newer.
2. Extract this ZIP file.
3. Open the extracted `Sales_Revenue_Analysis_Dashboard` folder in VS Code.
4. Open Terminal and run:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

5. A browser tab will open with the dashboard. If it does not, open the local URL shown in the terminal (usually `http://localhost:8501`).

## Open the dataset in Excel
Open `data/sales_data.xlsx` and use the `Sales Data` sheet. The data is synthetic/sample data for learning and demonstration.

## Build the Power BI version
Follow `powerbi/PowerBI_Build_Guide.md`, import `data/sales_data.xlsx`, create the measures from `powerbi/DAX_Measures.txt`, then save your report as `Sales_Revenue_Analysis.pbix`.

## Important
This ZIP includes a runnable dashboard project and all source data/documentation. It does **not** contain a native `.pbix` file; Power BI Desktop must create and save that file.

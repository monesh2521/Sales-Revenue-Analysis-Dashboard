# Power BI Desktop Build Guide

## 1. Import the data
1. Open Power BI Desktop.
2. Select **Get data > Excel workbook**.
3. Choose `data/sales_data.xlsx`.
4. Select **Sales Data** and click **Load**.
5. In the Fields pane, rename the table to `Sales` if needed.

## 2. Check data types
In Data view:
- Order Date: Date
- Quantity: Whole number
- Unit Price, Sales, Unit Cost, Profit: Decimal number or Fixed decimal number
- Discount: Decimal number
- Remaining descriptive fields: Text

## 3. Create measures
Select the Sales table, choose **New measure**, and copy each formula from `DAX_Measures.txt` one at a time.

## 4. Build the report page
Suggested layout:
- Top row: Card visuals for Total Revenue, Total Profit, Total Orders, Units Sold and Profit Margin %.
- Middle left: Line chart — Axis: Order Date (Month); Values: Total Revenue.
- Middle right: Donut chart — Legend: Category; Values: Total Revenue.
- Bottom left: Clustered bar chart — Y-axis: Product; X-axis: Total Revenue. Apply a Top N filter of 10 by Total Revenue.
- Bottom right: Bar/column chart — Axis: Region; Values: Total Revenue.
- Slicers: Order Date, Region, Category and Segment.

## 5. Formatting suggestions
- Use a clean light background with dark blue headings.
- Format currency measures in INR (₹).
- Turn on data labels for bar/donut charts.
- Use concise visual titles.
- Keep slicers aligned along the top or left side.
- Check **Format > Edit interactions** so slicers filter all relevant visuals.

## 6. Validate
- Clear all slicers and compare the KPI totals with the full dataset in Excel.
- Select one region and confirm all visuals update.
- Select a date range and confirm the trend changes.
- Check that profit margin is a percentage, not a currency.

## 7. Save and submit
Save the report as `Sales_Revenue_Analysis.pbix`.
Submit the `.pbix`, the source Excel/CSV file, and screenshots if your task portal asks for them.

## Data note
The included 700-row dataset is synthetic and created for this educational project. If your instructor or internship provider supplied a dataset, use that dataset instead and adjust the column names/measures as necessary.

# Tableau Build Guide (step by step)

Note: **Tableau Public cannot connect to MySQL/SQL servers** – it only reads files (CSV, Excel...).
So: keep the data in SQL for the "Storing data in DB / SQL operations" tasks, and connect Tableau to the CSV
(or to a CSV exported from your SQL query). Tableau Desktop (Professional / trial) can connect to MySQL directly.

## 1. Connect data
1. Open Tableau → **Connect → Text file** → choose the dataset CSV.
2. Data Source tab: check types – Date = Date, Country = Geographic role *Country/Region*,
   Region / Income Level / Subsidy Level = text dimensions, prices & Tax Percentage = numbers (decimal).
3. Confirm 27,468 rows and 10 columns. Click **Sheet 1**.

## 2. Worksheets (name each sheet exactly like the list)
| # | Sheet name | How to build |
|---|---|---|
| 1 | KPI Cards | Drag **Measure Names** to Columns, **Measure Values** to Text. Keep only AVG(Diesel), AVG(LPG), AVG(Petrol), AVG(Tax %). Set each to Average, format $0.00 and 0.00"%". |
| 2 | Petrol Map | Double-click **Country** (map appears). Drag **AVG(Petrol)** to Color. Choose a sequential colour palette. Title: *Global Comparison of Average Petrol Prices (USD per Liter)*. |
| 3 | Diesel Map | Same as above with Diesel. |
| 4 | Petrol Trend | Columns: YEAR(Date) (discrete or continuous). Rows: AVG(Petrol). Mark type Line, show labels. |
| 5 | Diesel Trend | Same with Diesel. |
| 6 | LPG Trend | Same with LPG. |
| 7 | Brent Crude Trend | Same with Brent crude oil price. |
| 8 | Tax by Region (Pie) | Mark type Pie. Region → Color, AVG(Tax %) → Angle, Region and AVG(Tax %) → Label. |
| 9 | Highest Tax-Paying Nations | Columns Country, Rows AVG(Tax %). Right-click Country → Filter → **Top 5 by AVG(Tax %)**. Sort descending. |
| 10 | Fuel Price Top 3 Countries | Filter Country to 3 countries (e.g. Canada, Mexico, United States). Columns: Country > Measure Names; Rows: Measure Values (AVG Petrol, Diesel, LPG). Colour = Measure Names. |
| 11 | Income Level Analysis | Columns Income Level, Rows AVG(Petrol) and AVG(Tax %) (needed for the Economic Impact scene). |
| 12 | Subsidy Level Analysis | Columns Subsidy Level, Rows AVG(Petrol), AVG(Diesel) (for the Subsidy scene). |

Optional calculated fields (Analysis → Create Calculated Field), e.g. `Petrol-Diesel Gap = AVG([Petrol Usd Liter]) - AVG([Diesel Usd Liter])`.
Whatever you create, write the exact count in the "Number of Calculated Fields" task.

## 3. Filters (Performance Testing → Utilization of Filters)
Country, Measure Names, Year(Date) (as Action filter), Region, Income Level, Subsidy Level.
On a filter card: ▼ → **Apply to Worksheets → Selected Worksheets / All Using This Data Source**. Show filters on the dashboard.

## 4. Dashboard
1. New Dashboard → Size: **Automatic** (or Range min 1000×700) so it is responsive.
2. Layout: KPI row on top; left = two maps; centre = four trend lines; right = pie + tax bar + top-3 bar.
3. Use **Tiled** containers, **Fit Entire View** on every sheet, light-blue background / navy text.
4. Dashboard → Actions → Add **Filter** action (Year / Country) so clicking updates other sheets.
5. Layout → **Device Preview** → add a Phone layout and Tablet layout (this is the "Responsive Design" evidence).
6. Name it **Dashboard1** (or a name you will remember).

## 5. Story (7 scenes)
New Story → size Automatic. For each scene drag a sheet/dashboard and add a caption:
1. Introduction – Problem statement and research question (KPI Cards)
2. Geographic Disparity – Petrol Map + Diesel Map
3. Temporal Trends – Petrol/Diesel/LPG/Brent trend lines
4. Taxation Policy – Pie + Highest Tax-Paying Nations
5. Economic Impact – Income Level Analysis
6. Subsidy Assessment – Subsidy Level Analysis
7. Conclusions & Recommendations – full Dashboard or Top-3 comparison + key takeaways text

## 6. Performance Testing (take screenshots as evidence)
* Help → Settings and Performance → **Start Performance Recording** → interact → **Stop** → view workbook.
* Amount of data: 27,468 rows × 10 columns (~2.7 MB).
* Count of filters, calculated fields, and visualizations – state the exact numbers you built.

## 7. Publish to Tableau Public
File → **Save to Tableau Public As…** → sign in → name workbook (e.g. `Global_Fuel_Prices`).
Browser opens the viz. Copy the URL up to the sheet name:
`https://public.tableau.com/views/Global_Fuel_Prices/Dashboard1` → put in `app/config.py`.
For the story use the story's sheet name, e.g. `.../Story1`. Make sure the workbook is not hidden
(Tableau Public → profile → workbook → Settings → *Show Sheets as Tabs* / visibility public).


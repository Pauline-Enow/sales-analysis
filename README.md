# Daily Food Sales Analysis

A Python project that analyses one week of food sales from a small Cameroonian food stand (eru, koki, achu, garri) to find which foods and which days bring in the most money.

## Tools used
- Python
- pandas (reading and analysing the data)
- matplotlib (drawing the charts)

## The data
`sales.csv` has 8 sales from Monday to Thursday, with 4 columns:

| Column | Meaning |
|---|---|
| day | Day of the sale (Mon–Thu) |
| food | Food sold |
| price | Price of one piece (FCFA) |
| quantity | Number of pieces sold |

The program adds a **total** column (price × quantity) for the money made on each sale.

## Key findings
- **Total money made:** 23,500 FCFA from 8 sales (average sale: 2,938 FCFA)
- **Eru made the most money:** 12,000 FCFA, which is 51.1% of all sales
- **Thursday was the best day:** 6,800 FCFA. Sales dipped on Tuesday, then grew every day after.
- - **Eru also sold the most pieces (12).** Koki was close behind with 11 pieces, but because it is cheap (500 FCFA) it made less than half of what eru made.

## Charts

### Money made per food
![Money made per food](money_per_food.png)

### Money made per day
![Money made per day](money_per_day.png)

### Share of money per food
![Share of money per food](share_per_food.png)

## How to run
1. Install the libraries:
   ```
   pip install pandas matplotlib
   ```
2. Keep `sales.csv` in the same folder as the code.
3. Run:
   ```
   python Daily_analysis.py
   ```
4. The results print in the terminal, and the 3 charts open one after another (close each window to see the next). The charts are also saved as PNG images.

## What I learned
- Loading a CSV file into a pandas DataFrame
- Creating a new column from other columns
- Filtering rows and grouping data with `groupby`
- Drawing and saving bar, line and pie charts with matplotlib

## Author
Pauline Enow

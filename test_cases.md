# Test Cases

## Normal Cases

| Test | Input or Action | Expected Result | Evidence |
|---|---|---|---|
| Load CSV | Run `python clean.py` | The source file is loaded and original row count is printed | Terminal output showed 24 starting rows |
| Remove duplicates | The two exact duplicate records in `expenses.csv` | Duplicate row count decreases | Terminal output showed 22 rows after cleaning |
| Fill missing category | Category is blank | Value becomes `Unknown` | `clean.csv` contains a row with `Unknown` |
| Fill missing description | Description is blank | Value becomes `No description` | `clean.csv` contains `No description` |
| Fill missing date | Date is blank | Value becomes `Unknown` | `clean.csv` contains a row with `Unknown` |
| Fill missing amount | Amount is blank | Missing amount is filled with the median valid amount | No missing amount remains in `clean.csv` |
| Category totals | All cleaned records | Each category is grouped once and totals are summed | `category_totals.csv` is generated |
| Bar chart | Category totals are available | A labelled bar chart is generated | `expense_chart.png` is a valid PNG image |

## Boundary Cases

| Test | Input or Action | Expected Result | Evidence |
|---|---|---|---|
| No missing values | Dataset has complete values | Median-filling code leaves values unchanged | Median check can be applied to the complete rows |
| Multiple duplicate copies | Same row appears more than once | `drop_duplicates()` keeps one copy | Repeated records are not counted twice |
| Empty string as missing value | A blank text field is read as `NaN` | Fill logic replaces it with a descriptive label | The blank category, date, description, and amount cases are handled |
| Zero expenses | An amount is zero | Zero is included in category totals | The code uses numeric sum and does not filter zeros |
| Only one category | Dataset contains one category | One bar is created | `bar()` accepts a one-item category list |
| Empty numeric amount column | No valid amounts exist | Script avoids calculating an invalid median | A guard checks whether valid amounts exist |

## Simple Testing Evidence

A successful run must provide all of these results:

1. `Starting row count: 24`
2. `Rows after removing duplicates: 22`
3. `Missing values remaining` displays only zeros
4. `clean.csv` exists and has 22 records
5. `category_totals.csv` exists
6. `expense_chart.png` exists as a PNG image

The test evidence was verified after running `python clean.py` in the project folder.

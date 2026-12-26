# Expense Tracker

Track spending in euros from the command line or in your browser. Add, edit, delete and search transactions, or view totals by category and month. The command line takes amounts in whole cents, so €6.50 goes in as `650`. The website takes euros, so enter `6.50`.

## Run the tracker

The tracker uses only the Python standard library. It has been tested with Python 3.14.3.

From the repository folder, run

```sh
python main.py
```

The tracker loads `expenses.json` from the directory where you run the command. If the file is missing, the tracker starts with an empty list. It saves changes after you finish adding a batch, edit a transaction or delete one.

> **Privacy tip**  
> Git tracks `expenses.json` in this repository. Use sample data here and check your changes before pushing. For personal records, run the script from a separate folder outside the repository using the full path to `main.py`.

## Run the website

From the repository folder, run

```sh
python web.py
```

Then open <http://localhost:8000>. Press `Ctrl+C` in the terminal to stop it.

The website uses the same `expenses.json` as the command line and is only available on your own computer. Use one at a time. The command line keeps its own copy of the list while it is open, so its next save would overwrite changes made on the website.

## Menu

| Option | Action | What to expect |
| --- | --- | --- |
| 1 | Add expenses | Enter a positive item count, then a category, a date as `YYYY-MM-DD` and a positive amount in cents for each item. |
| 2 | View all expenses | See each transaction with its current number, date and euro amount. Older records without a date show `No date`. |
| 3 | View spending summary | See each category total and the overall total. |
| 4 | Delete expense | Choose a number from the displayed list. Deletion is immediate. |
| 5 | Edit expense | Choose a transaction number and enter the replacement category, date and amount. |
| 6 | Search by category | Enter the full category name to see all matches, ignoring capitalisation. |
| 7 | View monthly report | See the total for each month in date order. Undated records are grouped under `No date`. |
| 8 | Exit | Close the tracker. |

The tracker tidies categories as you enter them, so `food` and ` Food ` are both saved as `Food` and grouped together.

## Try it with sample data

Starting with an empty list, choose option `1`, enter `3` for the item count and add these expenses.

| Category | Date | Amount in cents |
| --- | --- | ---: |
| Transport | 2026-12-01 | 220 |
| Food | 2026-12-02 | 650 |
| Transport | 2026-12-03 | 180 |

Choose option `3` to see the summary.

```text
Transport: €4.00
Food: €6.50
The total is €10.50
```

Choose option `6` and search for `transport` to see both fares individually. If you started with existing records, the summary and search results include those too.

## Project files

- [main.py](main.py) runs the menu, validates numbers and dates, and displays results.
- [web.py](web.py) runs the website, and [style.css](style.css) sets how it looks.
- [expenses.py](expenses.py) adds, edits, deletes and searches transactions.
- [calculations.py](calculations.py) totals expenses by category and by month.
- [storage.py](storage.py) loads and saves the transaction list as JSON.
- [project-map.html](project-map.html) is a clickable map of how these files work together. Download it and open it in your browser.

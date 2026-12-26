# Expense Tracker

Track spending in euros from the command line or in your browser. Add, edit, delete and search transactions, or view totals by category and month. The command line takes amounts in whole cents, so €6.50 goes in as `650`. The website takes euros, so enter `6.50`.

## Run the tracker

The tracker uses only the Python standard library. It has been tested with Python 3.14.3.

From the repository folder, run

```sh
python main.py
```

Both interfaces open `expenses.db` in the directory where you run the command. SQLite creates an empty database if none exists. Each add, edit or deletion is saved immediately.

> **Privacy tip**  
> Git tracks the sample `expenses.db` and the old `expenses.json`. For personal records, run both scripts by their full paths from the same private folder outside the repository.

## Run the website

From the repository folder, run

```sh
python web.py
```

Then open <http://localhost:8000>. Press `Ctrl+C` in the terminal to stop it.

The website runs locally. Refresh the page to see terminal changes. The terminal reloads the database each time the menu repeats. If an expense changes while a web form is open, review the latest values before trying again.

## Menu

| Option | Action | What to expect |
| --- | --- | --- |
| 1 | Add expenses | Enter a positive item count, then a category, a date as `YYYY-MM-DD` and a positive amount in cents for each item. |
| 2 | View all expenses | See each transaction with its stable ID, date and euro amount. Older records without a date show `No date`. |
| 3 | View spending summary | See each category total and the overall total. |
| 4 | Delete expense | Choose an ID from the displayed list. Deletion is immediate. |
| 5 | Edit expense | Choose a transaction ID and enter the replacement category, date and amount. |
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
- [expenses.py](expenses.py) provides category search and the original list helpers.
- [calculations.py](calculations.py) totals expenses by category and by month.
- [database.py](database.py) reads and writes the shared SQLite database.
- [storage.py](storage.py) contains the old JSON helpers.
- [project-map.html](project-map.html) is a clickable map of how these files work together. Download it and open it in your browser.

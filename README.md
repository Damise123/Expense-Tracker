# Expense Tracker

Track spending in euros from the terminal or a local website. Both interfaces use SQLite, so you can enter a purchase in one and see it in the other. Search by category or compare monthly totals.

## Quick start

You need Python 3 with the standard `sqlite3` module. No packages or separate database server are required.

From the repository folder, choose an interface. The included database contains sample expenses.

| Interface | Command | How to enter €6.50 | How to exit |
| --- | --- | --- | --- |
| Terminal | `python main.py` | `650` cents | Choose option `8` |
| [Local website](http://localhost:8000) | `python web.py` | `6.50` or `6,50` euros | Press `Ctrl+C` in the server terminal |

To use both at once, run the commands in separate terminals **from the same folder**. Open <http://localhost:8000> after starting the server. Refresh the browser to see terminal changes. The terminal reads the latest expenses when you choose a menu option.

## Where your expenses are saved

Both scripts open `expenses.db` in the folder where you run the command. SQLite creates an empty database if the file is missing. If your expenses seem to have disappeared, check which folder you started the app from.

Each change is saved immediately. Amounts are stored as whole cents. Each expense has a stable ID, so you can edit one of two identical purchases without changing the other. If someone edits or deletes a record while you have its web form open, the website rejects the outdated submission.

**Keep personal expenses out of Git.** The repository tracks both the sample database and the old `expenses.json` file. Neither interface reads or updates the JSON file anymore. Starting with a fresh database does not import old JSON records.

To start with a separate database on Windows, open PowerShell in the repository folder and run the following commands. Choose a new folder name if `MyExpenses` already contains a database.

```powershell
$tracker = (Get-Location).Path
New-Item -ItemType Directory -Force -Path "$HOME\MyExpenses" | Out-Null
Set-Location "$HOME\MyExpenses"
python "$tracker\main.py"
```

For the website, use `python "$tracker\web.py"` as the last command instead. The `$tracker` variable lasts only for the current PowerShell session.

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

Starting with an empty database, choose option `1`, enter `3` for the item count and add these expenses.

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

## Run the tests

From the repository folder, run all three scripts with assertions enabled (the Python default).

```sh
python test_calculations.py
python test_expenses.py
python test_database.py
```

The first checks category and monthly totals. The second checks the original list helpers and category search. Two `Invalid expense number.` messages are expected from the invalid-input tests. The third checks SQLite in memory, including duplicate purchases, missing IDs and stale edits. All three scripts should exit successfully. The HTTP server is tested separately.

To check the shared database manually, add the three sample expenses in the terminal, then open the website from the same folder. The total should be €10.50. Edit one fare in the browser and choose option `2` in the terminal to verify the change.

## Project files

- [main.py](main.py) runs the menu, validates numbers and dates, and displays results.
- [web.py](web.py) runs the website, and [style.css](style.css) sets how it looks.
- [expenses.py](expenses.py) provides category search and the original list helpers.
- [calculations.py](calculations.py) totals expenses by category and by month.
- [database.py](database.py) reads and writes the shared SQLite database.
- [storage.py](storage.py) contains the old JSON helpers.
- [project-map.html](project-map.html) is a clickable map of how these files work together. Download it and open it in your browser.

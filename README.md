# Expense Tracker

A Python command-line app that groups expenses by category and shows how much you spent in euros. Enter amounts in whole cents, so €6.50 goes in as `650`.

## Run the tracker

You need Python 3. The tracker uses only the standard library and has been tested with Python 3.10.

> **Before you run it**  
> Each run starts with an empty list and replaces `expenses.json` in the current working directory, even if you enter zero expenses. Back up any entries you want to keep. Git tracks this file, so use sample data when working in the repository.

From the repository folder, run

```sh
python expense_tracker.py
```

Enter the number of expenses, then a category and an amount for each one. Use the same spelling and capitalisation for repeated categories. The tracker treats `Food` and `food` as separate categories.

## Example

Enter `3` and use these transactions in order.

| Category | Amount in cents |
| --- | ---: |
| Transport | 220 |
| Food | 650 |
| Transport | 180 |

The tracker prints the individual entries, then shows the summary.

```text
Transport: €4.00
Food: €6.50
The total is €10.50
```

## How it works

- [expense_tracker.py](expense_tracker.py) collects input, prints the summary and saves the entries.
- [expenses.py](expenses.py) adds each transaction to the list as a dictionary.
- [calculations.py](calculations.py) adds the amounts for each category in a single pass.
- [storage.py](storage.py) writes the individual transactions to JSON. Amounts stay in cents in the file.

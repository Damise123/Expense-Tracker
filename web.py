"""Expense Tracker in the browser. Run `python web.py`, then open http://localhost:8000"""
import json
import re
from datetime import date, datetime
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import database
from calculations import total_by_category, total_by_month
from expenses import search_expenses

PORT = 8000
STYLE = Path(__file__).with_name("style.css")


def euros(cents):
    return f"€{cents / 100:,.2f}"


def month_name(month):
    if month == "No date":
        return month
    return datetime.strptime(month, "%Y-%m").strftime("%b %Y")


def read_expense(form):
    """Turn the form's text into a category, cents and date, or raise ValueError."""
    category = form.get("category", "").strip().capitalize()
    if not category:
        raise ValueError("Enter a category.")

    amount = form.get("amount", "").strip().replace(",", ".")
    if not re.fullmatch(r"[0-9]{1,9}(\.[0-9]{1,2})?", amount):
        raise ValueError("Enter an amount in euros, such as 6.50.")
    whole, _, part = amount.partition(".")
    cents = int(whole) * 100 + int(part.ljust(2, "0"))
    if cents == 0:
        raise ValueError("Enter an amount greater than zero.")

    try:
        day = datetime.strptime(form.get("date", "").strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Enter a real date.") from None
    return category, cents, day.date().isoformat()


def find_expense(expenses, expense_id):
    return next((item for item in expenses if item["id"] == expense_id), None)


class StaleExpense(ValueError):
    """The row changed after the browser displayed it."""


def handle_form(action, form):
    if action == "/add":
        database.insert_expense(*read_expense(form))
        return

    expense_id = int(form.get("id", "0"))
    current = find_expense(database.get_expenses(), expense_id)
    if current is None or current != json.loads(form.get("old", "null")):
        raise StaleExpense("That expense changed or was deleted. Review the list and try again.")
    if action == "/edit":
        saved = database.edit_expense(expense_id, *read_expense(form), expected=current)
    else:
        saved = database.delete_expense(expense_id, expected=current)
    if not saved:
        raise StaleExpense("That expense changed or was deleted. Review the list and try again.")


def bars(totals, label=str):
    biggest = max((amount for _, amount in totals), default=1)
    return "".join(
        f'<li><span>{escape(label(name))}</span><b>{euros(amount)}</b>'
        f'<i style="width:{amount / biggest * 100:.1f}%"></i></li>'
        for name, amount in totals
    ) or "<li>Nothing yet.</li>"


def expense_form(expenses, expense_id, typed):
    old = find_expense(expenses, expense_id)
    editing = old is not None
    values = {"category": "", "amount": "", "date": date.today().isoformat()}
    hidden = ""
    if editing:
        values = {"category": old["category"], "amount": f"{old['amount'] / 100:.2f}", "date": old["date"] or ""}
        hidden = (f'<input type="hidden" name="id" value="{expense_id}">'
                  f'<input type="hidden" name="old" value="{escape(json.dumps(old))}">')
    values.update({key: typed[key] for key in values if key in typed})
    names = "".join(f'<option value="{escape(name)}">' for name in sorted(total_by_category(expenses)))
    return f"""<form class="entry" id="entry" method="post" action="{'/edit' if editing else '/add'}">
<h2>{'Edit expense' if editing else 'Add an expense'}</h2>{hidden}
<label>Category <input name="category" list="categories" required autocomplete="off" value="{escape(values['category'])}"></label>
<label>Amount (€) <input name="amount" inputmode="decimal" placeholder="6.50" required autocomplete="off" value="{escape(values['amount'])}"></label>
<label>Date <input name="date" type="date" required value="{escape(values['date'])}"></label>
<datalist id="categories">{names}</datalist>
<button>{'Save changes' if editing else 'Add expense'}</button>{' <a href="/">Cancel</a>' if editing else ''}
</form>"""


def expense_rows(expenses, search):
    matches = search_expenses(expenses, search) if search else expenses
    ordered = sorted(matches, key=lambda item: item["date"] or "", reverse=True)
    return "".join(f"""<tr><td>{escape(item['date'] or 'No date')}</td><td>{escape(item['category'])}</td>
<td class="money">{euros(item['amount'])}</td><td class="actions"><a href="/?edit={item['id']}#entry">Edit</a>
<form method="post" action="/delete" onsubmit="return confirm('Delete this expense?')">
<input type="hidden" name="id" value="{item['id']}"><input type="hidden" name="old" value="{escape(json.dumps(item))}">
<button class="plain">Delete</button></form></td></tr>""" for item in ordered)


def page(search="", edit=0, error="", typed=None):
    expenses = database.get_expenses()
    if edit and find_expense(expenses, edit) is None:
        error = "That expense no longer exists."
        typed = None
    months = sorted(total_by_month(expenses).items())
    categories = sorted(total_by_category(expenses).items(), key=lambda pair: pair[1], reverse=True)
    rows = expense_rows(expenses, search)
    if rows:
        table = f'<table><thead><tr><th>Date</th><th>Category</th><th class="money">Amount</th><th></th></tr></thead><tbody>{rows}</tbody></table>'
    elif search:
        table = f"<p>No expenses in “{escape(search)}”. Search uses the full category name.</p>"
    else:
        table = "<p>No expenses yet. Add your first one above.</p>"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Expense Tracker</title><link rel="icon" href="data:,"><link rel="stylesheet" href="/style.css"></head><body><main>
<header><h1>Expense Tracker</h1><p><strong>{euros(sum(amount for _, amount in categories))}</strong> across {len(expenses)} {'expense' if len(expenses) == 1 else 'expenses'}</p></header>
{f'<p class="error" role="alert">{escape(error)}</p>' if error else ''}
{expense_form(expenses, edit, typed or {})}
<div class="reports"><section><h2>By month</h2><ul>{bars(months, month_name)}</ul></section>
<section><h2>By category</h2><ul>{bars(categories)}</ul></section></div>
<section><div class="list-head"><h2>Expenses</h2><form class="search" action="/"><input type="search" name="q" list="categories" aria-label="Search by category" placeholder="Category" value="{escape(search)}"><button>Search</button>{' <a href="/">Show all</a>' if search else ''}</form></div>
{table}</section>
</main></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def reply(self, body, status=200, kind="text/html"):
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def from_this_site(self):
        """Stop other websites open in the browser from reading or changing expenses."""
        host = self.headers.get("Host", "")
        origin = self.headers.get("Origin")
        port = self.server.server_port
        return host in (f"localhost:{port}", f"127.0.0.1:{port}") and origin in (None, f"http://{host}")

    def do_GET(self):
        url = urlsplit(self.path)
        query = {key: values[0] for key, values in parse_qs(url.query).items()}
        if not self.from_this_site():
            self.reply("Forbidden", 403)
        elif url.path == "/style.css":
            self.reply(STYLE.read_text(encoding="utf-8"), kind="text/css")
        elif url.path == "/":
            edit = query.get("edit", "")
            self.reply(page(query.get("q", "").strip(), int(edit) if re.fullmatch("[0-9]{1,19}", edit) else 0))
        else:
            self.reply("Not found", 404)

    def do_POST(self):
        if not self.from_this_site():
            self.reply("Forbidden", 403)
        elif self.path not in ("/add", "/edit", "/delete"):
            self.reply("Not found", 404)
        else:
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 65536:
                    raise ValueError
                body = self.rfile.read(length).decode()
            except ValueError:
                self.reply("Invalid form size or encoding.", 400)
                return
            form = {key: values[0] for key, values in parse_qs(body, keep_blank_values=True).items()}
            try:
                handle_form(self.path, form)
            except StaleExpense as problem:
                self.reply(page(error=str(problem)), 400)
            except ValueError as problem:
                raw_id = form.get("id", "")
                edit = int(raw_id) if self.path == "/edit" and re.fullmatch("[0-9]{1,19}", raw_id) else 0
                self.reply(page(edit=edit, error=str(problem), typed=form), 400)
            else:
                # Redirect so refreshing the page does not send the form again.
                self.send_response(303)
                self.send_header("Location", "/")
                self.send_header("Content-Length", "0")
                self.end_headers()


if __name__ == "__main__":
    print(f"Expense Tracker is at http://localhost:{PORT} (press Ctrl+C to stop)")
    try:
        with HTTPServer(("127.0.0.1", PORT), Handler) as server:
            server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")
    finally:
        database.close_connection()

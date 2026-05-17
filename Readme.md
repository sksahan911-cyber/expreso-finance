# Expreso Finance 
## Video Demo: <https://youtu.be/ZFArtZ2HOhI>

### Description: 
Expreso Finance is a simple business finance tracker I built for my 
family's electric rickshaw company, Expreso, which runs under RIT 
Enterprise. Like most small businesses in India, our finances have always 
lived in paper notebooks, scattered receipts, and quick mental math. It 
works, but it never really gives a clear picture of where the money is 
going. CS50x finally gave me the tools to fix that.

The application lets a user log every income and expense, organize them 
by category, and instantly see total income, total expenses, and the 
current balance on a clean dashboard. It is minimal on purpose — no 
clutter, no learning curve, just the essentials done well so anyone in 
the family can use it.

I built this project using Python with Flask, SQLite for the database, 
and HTML, CSS, and Bootstrap for the frontend. Every technology in it is 
something CS50x taught me, from Python and SQL to sessions and password 
hashing.

## Project Structure

### app.py
This is the heart of the application. It contains all the Flask routes 
that power the website — registration, login, logout, dashboard, adding 
transactions, and viewing history. It also handles the database 
connection, session management, and password hashing using Werkzeug.

### finance.db
The SQLite database that stores everything. It has two tables — `users` 
which keeps track of registered accounts with their hashed passwords, and 
`transactions` which stores every income and expense entry tied to a 
specific user.

### templates/
This folder holds all the HTML files that make up the visible part of 
the application.

- **layout.html** — the base template every other page extends from. It 
contains the navigation bar and the overall page structure.
- **index.html** — the landing page that greets users and links them to 
register or login.
- **register.html** — the registration form for new users.
- **login.html** — the login form for existing users.
- **dashboard.html** — the main page after login, showing total income, 
total expenses, and balance in three clean cards.
- **add.html** — the form for adding a new income or expense entry.
- **history.html** — a table showing every transaction the user has 
logged, with badges to distinguish income from expenses.

### static/
Holds static assets like CSS files. The application uses Bootstrap via 
CDN so this folder stays minimal.

## Design Decisions

A few choices I made along the way that I want to mention.

**Why Flask instead of Django?** Flask is what CS50 taught us, and it 
also happens to be lightweight and perfect for a project this size. 
Django would have been overkill.

**Why SQLite?** Same reason. SQLite is built into Python, requires no 
server setup, and stores the entire database in a single file. For a 
small business application that runs locally, it is the right choice.

**Why fixed categories?** I chose to give users a fixed list of 
categories — fuel, maintenance, salary, spare parts, sales, and other — 
instead of letting them type custom ones. This was intentional. Free 
text fields lead to messy data, and for a business as specific as ours, 
these categories cover almost everything.

**Why Bootstrap?** I wanted the application to look clean and 
professional without spending days writing custom CSS. Bootstrap gave 
me that for free.

**Why minimal features?** I deliberately resisted the urge to add 
charts, graphs, monthly reports, or any of the other things every 
finance app has. The point of this tool is that it is easy. Adding 
features would have made it harder to use, not better.

## What's Next

If I keep working on this project after CS50x, the things I want to add 
are simple monthly summaries, a way to filter the history by date or 
category, and eventually a way to export data as a CSV or PDF for tax 
season. But for now, what exists works, and that is enough.

## Acknowledgements

This project was built with guidance from CS50x lectures, the official 
CS50 Duck Debugger, and conversations with Claude AI and GitHub Copilot 
as coding assistants. The core logic, design decisions, and 
implementation are my own.
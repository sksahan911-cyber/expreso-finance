# Built with guidance from Claude AI (Anthropic) and Github Copilot (OpenAI)
from flask import Flask, render_template, request, redirect, session
from flask_session import Session
from cs50 import SQL
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)

# Configure session 
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure database
db = SQL("sqlite:///finance.db")
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        if not username:
            return render_template("register.html", error="Username is required.")
        if not password:
            return render_template("register.html", error="Password is required.")
        if password != confirmation:
            return render_template("register.html", error="Passwords do not match.")

        # Check if username already exists
        existing_user = db.execute("SELECT * FROM users WHERE username = ?", username)
        if existing_user:
            return render_template("register.html", error="Username already taken.")

        # Hash the password and insert the new user into the database
        hashed_password = generate_password_hash(password)
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", username, hashed_password)

        return redirect("/login")
    else:
        return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username:
            return render_template("login.html", error="Username is required.")
        if not password:
            return render_template("login.html", error="Password is required.")

        # Query database for username
        user = db.execute("SELECT * FROM users WHERE username = ?", username)

        if len(user) != 1 or not check_password_hash(user[0]["hash"], password):
            return render_template("login.html", error="Invalid username or password.")

        # Remember which user has logged in
        session["user_id"] = user[0]["id"]

        return redirect("/dashboard")
    else:
        return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/dashboard")
def dashboard():
    if not session.get("user_id"):
        return redirect("/login")
    
    user_id = session["user_id"]
    
    # Get total income
    income = db.execute("SELECT SUM(amount) AS total FROM transactions WHERE user_id = ? AND type = 'income'", user_id)
    total_income = income[0]["total"] if income[0]["total"] else 0
    
    # Get total expenses
    expenses = db.execute("SELECT SUM(amount) AS total FROM transactions WHERE user_id = ? AND type = 'expense'", user_id)
    total_expenses = expenses[0]["total"] if expenses[0]["total"] else 0
    
    # Calculate balance
    balance = total_income - total_expenses
    
    return render_template("dashboard.html", 
                           total_income=total_income, 
                           total_expenses=total_expenses, 
                           balance=balance)

@app.route("/add", methods=["GET", "POST"])
def add():
    if not session.get("user_id"):
        return redirect("/login")
    
    if request.method == "POST":
        type = request.form.get("type")
        category = request.form.get("category")
        amount = request.form.get("amount")
        description = request.form.get("description")
        date = request.form.get("date")

        if not type or not category or not amount or not date:
            return render_template("add.html", error="All fields required.")

        # Insert transaction into database
        db.execute("INSERT INTO transactions (user_id, type, category, amount, description, date) VALUES (?, ?, ?, ?, ?, ?)",
                   session["user_id"], type, category, float(amount), description, date)

        return redirect("/dashboard")
    
    return render_template("add.html")

@app.route("/history")
def history():
    if not session.get("user_id"):
        return redirect("/login")
    
    transactions = db.execute("SELECT * FROM transactions WHERE user_id = ? ORDER BY date DESC", session["user_id"])
    
    return render_template("history.html", transactions=transactions)
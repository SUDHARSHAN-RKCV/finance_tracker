from flask import Flask, request, session, redirect, url_for
import model
import view

app = Flask(__name__)
app.secret_key = 'super-secure-secret'

@app.route("/")
def home():
    return view.home()

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form['username']
        pwd = request.form['password']
        if model.authenticate(user, pwd):
            session['username'] = user
            return redirect(url_for('dashboard'))
        else:
            return view.login_form("Invalid credentials")
    return view.login_form()

@app.route("/dashboard")
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    txns = [t for t in model.transactions if t['user'] == session['username']]
    return view.dashboard(txns)

@app.route("/add", methods=["POST"])
def add_txn():
    if 'username' not in session:
        return redirect(url_for('login'))
    amt = request.form['amount']
    cat = request.form['category']
    model.add_transaction(session['username'], amt, cat)
    return redirect(url_for('dashboard'))

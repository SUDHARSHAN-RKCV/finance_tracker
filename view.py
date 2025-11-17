from flask import render_template, redirect, request, session

def home():
    return render_template("home.html")

def login_form(error=None):
    return render_template("login.html", error=error)

def dashboard(transactions):
    return render_template("dashboard.html", transactions=transactions)

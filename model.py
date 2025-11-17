from werkzeug.security import generate_password_hash, check_password_hash

users = {}
transactions = []

def create_user(username, password):
    users[username] = generate_password_hash(password)

def authenticate(username, password):
    phash = users.get(username)
    return phash and check_password_hash(phash, password)

def add_transaction(username, amount, category):
    transactions.append({'user': username, 'amount': amount, 'category': category})

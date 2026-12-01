# Exemplo educacional de código propositalmente vulnerável
# Uso exclusivo para testes do agente GuardAI (Blue Team)

import sqlite3
from flask import Flask, request

app = Flask(__name__)
API_SECRET = "sk_live_123456789_secreta"

@app.route("/user")
def get_user():
    username = request.args.get("name")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return str(cursor.fetchall())

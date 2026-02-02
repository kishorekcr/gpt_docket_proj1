from flask import Flask
from flaskext.mysql import MySQL
import os

app = Flask(__name__)

# MySQL configuration from ENV
app.config['MYSQL_DATABASE_HOST'] = os.getenv("DB_HOST")
app.config['MYSQL_DATABASE_USER'] = os.getenv("DB_USER")
app.config['MYSQL_DATABASE_PASSWORD'] = os.getenv("DB_PASSWORD")
app.config['MYSQL_DATABASE_DB'] = os.getenv("DB_NAME")

mysql = MySQL()
mysql.init_app(app)

@app.route("/")
def home():
    try:
        conn = mysql.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT 'DB Connected Successfullaay 🔥'")
        result = cursor.fetchone()
        return result[0]
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

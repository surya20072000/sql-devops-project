from flask import Flask, request, jsonify
import mysql.connector
import time

app = Flask(__name__)

# Wait for MySQL to be ready
while True:
    try:
        db = mysql.connector.connect(
            host="mysql",
            user="root",
            password="root",
            database="usersdb"
        )
        print("Connected to MySQL")
        break
    except:
        print("Waiting for MySQL...")
        time.sleep(5)

# Home page
@app.route("/")
def home():
    return "Flask + MySQL DevOps Project Running!"

# Add user API
@app.route("/adduser", methods=["POST"])
def add_user():
    data = request.json
    name = data["name"]
    email = data["email"]

    cursor = db.cursor()
    cursor.execute("INSERT INTO users(name,email) VALUES(%s,%s)", (name,email))
    db.commit()

    return "User added successfully"

# Get users API
@app.route("/users", methods=["GET"])
def get_users():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users")
    result = cursor.fetchall()

    users = []
    for row in result:
        users.append({
            "id": row[0],
            "name": row[1],
            "email": row[2]
        })

    return jsonify(users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

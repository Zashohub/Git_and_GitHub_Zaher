import os
import json
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

mongo_uri = os.getenv("MONGO_URI")
client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
db = client["devops_assignment"]
collection = db["users"]
todo_collection = db["todo_items"]

@app.route("/api", methods=["GET"])
def get_api_data():
    with open("data.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    return jsonify(data)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        role = request.form.get("role", "").strip()
        try:
            collection.insert_one({"name": name, "email": email, "role": role})
            return redirect(url_for("success"))
        except Exception as e:
            return render_template("index.html", error=f"Database error: {str(e)}")
    return render_template("index.html")

@app.route("/todo", methods=["GET"])
def todo_page():
    return render_template("todo.html")

@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    item_name = request.form.get("itemName", "").strip()
    item_description = request.form.get("itemDescription", "").strip()
    try:
        todo_collection.insert_one({"itemName": item_name, "itemDescription": item_description})
        return redirect(url_for("success"))
    except Exception as e:
        return f"Error submitting To-Do item: {str(e)}", 500

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

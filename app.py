import json
import os
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, render_template, request, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data.json"

# Load variables from .env when present (MONGODB_URI, MONGODB_DB, MONGODB_COLLECTION)
load_dotenv(BASE_DIR / ".env")

app = Flask(__name__)

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://127.0.0.1:27017")
MONGODB_DB = os.getenv("MONGODB_DB", "devops_assignment")
MONGODB_COLLECTION = os.getenv("MONGODB_COLLECTION", "submissions")


def get_collection():
    """Connect to MongoDB and return the submissions collection."""
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    return client[MONGODB_DB][MONGODB_COLLECTION]


# ---------- Task 1: JSON API route ----------
@app.route("/api", methods=["GET"])
def api():
    """Read the backend JSON file and return its content as a JSON list."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return jsonify({"error": "Backend file data.json was not found."}), 500
    except json.JSONDecodeError:
        return jsonify({"error": "Backend file data.json is not valid JSON."}), 500

    if not isinstance(data, list):
        return jsonify({"error": "data.json must contain a JSON list."}), 500

    return jsonify(data)


# ---------- Task 2: Frontend form + MongoDB Atlas ----------
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", error=None, form={})


@app.route("/submit", methods=["POST"])
def submit():
    form = {
        "name": (request.form.get("name") or "").strip(),
        "email": (request.form.get("email") or "").strip(),
        "course": (request.form.get("course") or "").strip(),
        "message": (request.form.get("message") or "").strip(),
    }

    # Basic validation: show the error on the same page, no redirect
    if not form["name"] or not form["email"]:
        return (
            render_template(
                "index.html",
                error="Name and email are required. Please fill both fields.",
                form=form,
            ),
            400,
        )

    document = {**form, "created_at": datetime.now(timezone.utc)}

    try:
        result = get_collection().insert_one(document)
    except PyMongoError as exc:
        # Database / connection failure: show the error on the same page
        app.logger.exception("MongoDB insert failed")
        return (
            render_template(
                "index.html",
                error=(
                    f"Could not save your data to MongoDB ({type(exc).__name__}). "
                    "Please check that your MongoDB Atlas connection string is correct "
                    "and the cluster is reachable, then try again."
                ),
                form=form,
            ),
            500,
        )

    # Success: redirect to the success page
    return redirect(url_for("success", id=str(result.inserted_id)))


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

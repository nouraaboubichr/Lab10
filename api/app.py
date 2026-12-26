from flask import Flask, jsonify
import psycopg2
import logic

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify(logic.index())

@app.get("/hello")
def hello():
    return jsonify(logic.hello())

@app.get("/health")
def health():
    return jsonify(status="UP")

@app.get("/data")
def data():
    try:
        return jsonify(logic.database_version(psycopg2.connect))
    except psycopg2.Error:
        return jsonify(error="Database unavailable"), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return f"Running as user: {os.getlogin() if hasattr(os, 'getlogin') else 'unknown'}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
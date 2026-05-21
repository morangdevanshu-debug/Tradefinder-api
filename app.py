"""
TradeFinder Pro - Angel One SmartAPI Backend
Deploy this FREE on Render.com — works from any device including Android tablet
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

ANGEL_BASE = "https://apiconnect.angelbroking.com"

BASE_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "X-UserType": "USER",
    "X-SourceID": "WEB",
    "X-ClientLocalIP": "192.168.1.1",
    "X-ClientPublicIP": "103.21.58.192",
    "X-MACAddress": "fe80::216e:6507:4b90:3719",
}

@app.route("/")
def home():
    return jsonify({"status": True, "message": "TradeFinder Pro API is live ✅"})

@app.route("/health")
def health():
    return jsonify({"status": True})

@app.route("/login", methods=["POST"])
def login():
    b = request.json or {}
    headers = {**BASE_HEADERS, "X-PrivateKey": b.get("apiKey", "")}
    try:
        r = requests.post(
            f"{ANGEL_BASE}/rest/auth/angelbroking/user/v1/loginByPassword",
            headers=headers,
            json={"clientcode": b.get("clientId"), "password": b.get("password"), "totp": b.get("totp")},
            timeout=15,
        )
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify({"status": False, "message": str(e)}), 500

@app.route("/proxy", methods=["POST"])
def proxy():
    b = request.json or {}
    endpoint = b.get("endpoint", "")
    method   = b.get("method", "GET").upper()
    jwt      = b.get("jwt", "")
    api_key  = b.get("apiKey", "")
    payload  = b.get("payload", None)
    headers  = {**BASE_HEADERS, "Authorization": jwt, "X-PrivateKey": api_key}
    url      = f"{ANGEL_BASE}{endpoint}"
    try:
        if method == "POST":
            r = requests.post(url, headers=headers, json=payload, timeout=15)
        else:
            r = requests.get(url, headers=headers, timeout=15)
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify({"status": False, "message": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

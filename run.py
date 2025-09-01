from flask import Flask, jsonify
import threading
import time

app = Flask(__name__)

# --------------------------
# Example DNS Monitoring Logic
# --------------------------
def monitor_dns():
    while True:
        # You can replace this with your actual DNS cache monitoring logic
        print("[*] Monitoring DNS cache...")
        time.sleep(5)

# --------------------------
# Flask Routes
# --------------------------

@app.route("/")
def home():
    return "✅ DNS Monitoring Tool is Running! Visit /status for details."

@app.route("/status")
def status():
    return jsonify({
        "status": "running",
        "service": "DNS Monitor",
        "message": "Monitoring in background..."
    })

# You can add more routes like /dns, /logs, etc. depending on your needs

# --------------------------
# Run Flask + Background Thread
# --------------------------
if __name__ == "__main__":
    # Start DNS monitoring in background
    t = threading.Thread(target=monitor_dns, daemon=True)
    t.start()

    # Start Flask server
    app.run(debug=True, host="0.0.0.0", port=5000)

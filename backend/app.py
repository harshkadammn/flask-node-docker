from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Flask backend is running",
        "endpoint": "POST /process"
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/process", methods=["POST"])
def process():
    data = request.get_json(silent=True) or {}

    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip()
    message = str(data.get("message", "")).strip()

    if not name or not email or not message:
        return jsonify({
            "error": "Name, email, and message are required."
        }), 400

    # This is where backend-side processing takes place.
    print(f"Received submission from {name} ({email})")

    return jsonify({
        "message": f"Thank you, {name}! Your information was received successfully.",
        "received_data": {
            "name": name,
            "email": email,
            "message": message
        }
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

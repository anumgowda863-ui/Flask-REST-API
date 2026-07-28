from flask import Flask
from routes import user_routes

# Create Flask app
app = Flask(__name__)

# Register all routes from routes.py
app.register_blueprint(user_routes)

# Home Route
@app.route("/")
def home():
    return {
        "message": "Welcome to the Flask REST API",
        "developer": "Anushree",
        "version": "1.0",
        "status": "Running Successfully"
    }, 200


if __name__ == "__main__":
    app.run(debug=True)
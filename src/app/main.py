from flask import Flask, jsonify
from src.app.routes import setup_routes

app = Flask(__name__)

# Initialize routes
setup_routes(app)

# Import and initialize the new feature
from src.features.mock_e803a9.feature import initialize_feature

initialize_feature(app)

@app.route('/')
def index():
    return jsonify({"message": "Welcome to the main application!"})

if __name__ == '__main__':
    app.run(debug=True)
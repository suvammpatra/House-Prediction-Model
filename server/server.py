# Import Flask class and helper functions to handle requests and JSON responses
from flask import Flask, request, jsonify

# Import utility file where ML model and helper functions are defined
import util

# Create a Flask application instance
app = Flask(__name__)

# 🔑 Load trained ML model and column data once when the server starts
# This prevents loading the model again for every request
util.load_saved_artifacts()

@app.after_request
def add_no_cache_headers(response):
    response.headers["Cache-Control"] = "no-store"
    return response


# -------------------- API: Get all location names --------------------
# This endpoint returns all available locations from the dataset
@app.route('/get_location_names', methods=['GET'])
def get_location_names():
    
    # Create JSON response containing list of locations
    response = jsonify({
        'locations': util.get_location_names()
    })
    
    # Allow cross-origin requests (important for frontend integration)
    response.headers.add('Access-Control-Allow-Origin', '*')
    
    return response


# -------------------- API: Predict home price --------------------
# This endpoint predicts home price based on user input
@app.route('/predict_home_price', methods=['POST'])
def predict_home_price():
    
    # Read input values sent from frontend / Postman
    total_sqft = float(request.form['total_sqft'])  # area in square feet
    location = request.form['location']             # location name
    bhk = int(request.form['bhk'])                   # number of bedrooms
    bath = int(request.form['bath'])                 # number of bathrooms

    # Call ML model to get estimated price
    estimated_price = util.get_estimated_price(
        location, total_sqft, bhk, bath
    )

    # Send predicted price back as JSON
    response = jsonify({
        'estimated_price': estimated_price
    })
    
    # Allow cross-origin requests
    response.headers.add('Access-Control-Allow-Origin', '*')
    
    return response

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})


# -------------------- Start Flask server --------------------
# This block runs only when this file is executed directly
if __name__ == "__main__":
    print("starting python Flask server for Home Price Prediction...")
    
    # Start Flask development server
    app.run(debug=False)

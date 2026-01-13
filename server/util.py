# Used to read column names from JSON file
import json

# Used to load the trained machine learning model (.pickle)
import pickle

# Used for numerical operations and array creation
import numpy as np


# Global variable to store location names
__locations = None

# Global variable to store all feature/column names
__data_columns = None

# Global variable to store the trained ML model
__model = None


# -------------------- Price Prediction Function --------------------
# Predicts the house price using location, sqft, bhk, and bath
def get_estimated_price(location, sqft, bhk, bath):

    # Try to find index of the given location in data columns
    try:
        loc_index = __data_columns.index(location.lower())
    except:
        # If location not found, set index to -1
        loc_index = -1

    # Create an input array with zeros for all features
    x = np.zeros(len(__data_columns))

    # Assign numerical input values
    x[0] = sqft   # total square feet
    x[1] = bath   # number of bathrooms
    x[2] = bhk    # number of bedrooms

    # Apply one-hot encoding for location if it exists
    if loc_index >= 0:
        x[loc_index] = 1

    # 🔑 Model predicts LOG(price)
    log_price = __model.predict([x])[0]

    # Convert log-price back to original price scale
    price = np.expm1(log_price)

    # Return final price rounded to 2 decimal places
    return round(price, 2)


# -------------------- Get Location Names --------------------
# Returns the list of available locations
def get_location_names():
    return __locations


# -------------------- Load Saved Model & Columns --------------------
# Loads trained model and feature columns from disk
def load_saved_artifacts():
    print("loading saved artifacts... start")

    # Declare global variables so they can be updated here
    global __data_columns
    global __locations
    global __model

    # Load column names from JSON file
    with open("./artifacts/columns.json", "r") as f:
        __data_columns = json.load(f)["data_columns"]

        # Locations start from index 3 (after sqft, bath, bhk)
        __locations = __data_columns[3:]

    # Load trained ML model from pickle file
    with open("./artifacts/bangalore_home_prices_model.pickle", "rb") as f:
        __model = pickle.load(f)

    print("loading saved artifacts... done")


# -------------------- Standalone Testing --------------------
# This block runs only when this file is executed directly
if __name__ == "__main__":

    # Load model and column data
    load_saved_artifacts()

    # Print all available locations
    print(get_location_names())

    # Test price predictions with different inputs
    print(get_estimated_price("1st Phase JP Nagar", 1000, 3, 3))
    print(get_estimated_price("1st Phase JP Nagar", 1000, 2, 2))
    print(get_estimated_price("Kalahalli", 1000, 2, 2))  # other location
    print(get_estimated_price("Ejipura", 1000, 2, 2))    # other location

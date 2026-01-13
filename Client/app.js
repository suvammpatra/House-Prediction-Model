const API = "http://127.0.0.1:5000";

// Load locations when page loads
window.onload = function () {
    fetch(API + "/get_location_names")
        .then(response => response.json())
        .then(data => {
            const locationSelect = document.getElementById("location");
            data.locations.forEach(loc => {
                const option = document.createElement("option");
                option.value = loc;
                option.text = loc;
                locationSelect.appendChild(option);
            });
        });
};

// Predict price
function predictPrice() {
    const sqft = document.getElementById("sqft").value;
    const bhk = document.getElementById("bhk").value;
    const bath = document.getElementById("bath").value;
    const location = document.getElementById("location").value;

    const resultDiv = document.getElementById("result");
    resultDiv.innerText = "Calculating... ⏳";

    const formData = new FormData();
    formData.append("total_sqft", sqft);
    formData.append("bhk", bhk);
    formData.append("bath", bath);
    formData.append("location", location);

    fetch("http://127.0.0.1:5000/predict_home_price", {
        method: "POST",
        body: formData,
        cache: "no-store"   // 🚫 prevent stale responses
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Server error");
        }
        return response.json();
    })
    .then(data => {
        resultDiv.innerText = `₹ ${data.estimated_price} Lakhs`;
    })
    .catch(err => {
        console.error(err);
        resultDiv.innerText = "⚠️ Server issue. Try again.";
    });
}


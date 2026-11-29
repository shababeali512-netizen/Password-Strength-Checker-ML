
from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load the trained machine learning model
with open("password_strength_model.pkl", "rb") as file:
    model = pickle.load(file)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        password = request.form.get("password", "")

        # This input format must match your model's training data
        prediction = model.predict([password])[0]

        result = str(prediction).lower()

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)

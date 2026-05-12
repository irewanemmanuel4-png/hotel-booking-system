from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "My Hotel Booking Website is Working!"

app.run(debug=True)
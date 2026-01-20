from flask import Flask, render_template, request
import csv
from user import User

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        age = request.form.get("age")
        gender = request.form.get("gender")
        income = request.form.get("income")

        user = User(age, gender, income)

        with open("users.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(user.to_list())

        return "Data saved successfully"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, port=5001)
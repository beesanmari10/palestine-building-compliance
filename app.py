from flask import Flask, render_template, request
from math import isfinite
from rules_data import RULES
from engine import build_report

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    report = None
    error = None

    if request.method == "POST":

        zone = request.form.get("zone")
        design = {}

        if zone not in RULES:
            error = "Invalid residential zone."

        else:
            try:
                for parameter in RULES[zone]["rules"]:

                    value = request.form.get(parameter, "").strip()

                    if value != "":
                        number = float(value)

                        if not isfinite(number) or number < 0:
                            raise ValueError(f"Invalid value for {parameter}")

                        if parameter == "max_floors" and not number.is_integer():
                            raise ValueError("Number of floors must be a whole number.")

                        design[parameter] = number

                report = build_report(zone, design)

            except ValueError as e:
                error = str(e)

    return render_template("index.html", report=report, error=error)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
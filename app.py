from flask import Flask, render_template, request
from math import isfinite
from rules_data import RULES
from engine import check_design, find_missing_parameters

app = Flask(__name__)

PARAMETERS = {
    "max_coverage_pct": "النسبة المئوية للبناء (%)",
    "max_floor_area_ratio_pct": "النسبة الطابقية (%)",
    "max_floors": "عدد الطوابق",
    "max_height_m": "ارتفاع البناء (م)",
    "min_front_setback_m": "الارتداد الأمامي (م)",
    "min_rear_setback_m": "الارتداد الخلفي (م)",
    "min_side_setback_m": "الارتداد الجانبي (م)",
    "min_garden_pct": "نسبة مساحة الحديقة (%)",
}


@app.route("/", methods=["GET", "POST"])
def home():

    zone = "residential_a"
    design = {}
    values = {}
    results = None
    missing = []
    passed = 0
    failed = 0
    error = None

    if request.method == "POST":

        zone = request.form.get("zone")
        values = request.form.to_dict()

        if zone not in RULES:
            error = "تصنيف منطقة السكن غير صالح."

        else:
            try:
                for parameter in RULES[zone]["rules"]:

                    value = request.form.get(parameter, "").strip()

                    if value != "":
                        number = float(value)

                        if not isfinite(number) or number < 0:
                            raise ValueError(PARAMETERS[parameter])

                        if parameter == "max_floors" and not number.is_integer():
                            raise ValueError(PARAMETERS[parameter])

                        design[parameter] = number

                results = check_design(zone, design)
                missing = find_missing_parameters(zone, design)

                for result in results.values():
                    if result["passed"]:
                        passed += 1
                    else:
                        failed += 1

            except ValueError:
                error = "يرجى التأكد من صحة القيم المدخلة."

    return render_template(
        "index.html",
        rules=RULES,
        parameters=PARAMETERS,
        zone=zone,
        values=values,
        results=results,
        missing=missing,
        passed=passed,
        failed=failed,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)
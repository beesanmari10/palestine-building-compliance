from rules_data import RULES


def get_rule(zone, parameter):
    return RULES[zone]["rules"][parameter]

def complies(zone, parameter, value):
    result = check_rule(zone, parameter, value)
    return result["passed"]

def check_rule(zone, parameter, value):
    rule = get_rule(zone, parameter)
    if rule["type"] == "max":
        margin = rule["limit"] - value
    elif rule["type"] == "min":
        margin = value - rule["limit"]
    else:
        raise ValueError("Invalid rule type")

    return {
        "parameter": parameter,
        "value": value,
        "limit": rule["limit"],
        "passed": margin >= 0,
        "margin": margin,
        "source": rule["source"],
    }

def check_design(zone, design):
    results = {}
    for parameter, value in design.items():
        results[parameter] = check_rule(zone, parameter, value)
    return results

def find_missing_parameters(zone, design):
    required_parameters = set(RULES[zone]["rules"].keys())
    provided_parameters = set(design.keys())
    missing_parameters = required_parameters - provided_parameters
    return sorted(missing_parameters)

def format_result(result):
    status = "PASS" if result["passed"] else "FAIL"
    detail = f'{result["value"]} (limit {result["limit"]}, off by {abs(result["margin"])})'
    if result["passed"]:
        detail = f'{result["value"]} (limit {result["limit"]})'
    return f'{result["parameter"]}: {status} - {detail} [{result["source"]}]'


def build_report(zone, design):
    results = check_design(zone, design)
    missing = find_missing_parameters(zone, design)

    lines = [f'Zone: {RULES[zone]["name_ar"]} ({zone})', ""]
    violations = 0
    for result in results.values():
        lines.append(format_result(result))
        if not result["passed"]:
            violations += 1

    if missing:
        lines.append("")
        lines.append("NOT CHECKED (no value supplied): " + ", ".join(missing))

    lines.append("")
    if violations > 0:
        lines.append(f"Result: NON-COMPLIANT ({violations} violation(s))")
    elif missing:
        lines.append(f"Result: no violations in the values supplied, but {len(missing)} rule(s) were not checked")
    else:
        lines.append("Result: COMPLIANT with all rules checked")
    return "\n".join(lines)


if __name__ == "__main__":
    design = {
        "max_coverage_pct": 40,
        "max_floor_area_ratio_pct": 200,
        "max_floors": 5,
        "max_height_m": 19,
        "min_front_setback_m": 5,
        "min_rear_setback_m": 3,
        "min_side_setback_m": 3,
        "min_garden_pct": 12,
    }
    print(build_report("residential_b", design))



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


print("height 17:", complies("residential_a", "max_height_m", 17))  # expect: true
print("height 18:", complies("residential_a", "max_height_m", 18))  # expect: true
print("height 19:", complies("residential_a", "max_height_m", 19))  # expect: false
print("front setback 4:", complies("residential_a", "min_front_setback_m", 4))  # expect: false
print("front setback 5:", complies("residential_a", "min_front_setback_m", 5))  # expect: true
print("front setback 6:", complies("residential_a", "min_front_setback_m", 6))  # expect: true

print(check_rule("residential_a", "max_height_m", 19))  # expect: margin -1, passed false
print(check_rule("residential_a", "min_front_setback_m", 4))  # expect: margin -1, passed false
print(check_rule("residential_a", "min_front_setback_m", 5))  # expect: margin 0, passed true
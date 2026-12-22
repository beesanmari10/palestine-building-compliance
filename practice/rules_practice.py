def complies_with_front_setback(distance, minimum_distance):
    if distance >= minimum_distance:
        return True
    else:
        return False

print(complies_with_front_setback(10, 5))  # Output: True
print(complies_with_front_setback(3, 5))  # Output: False
print(complies_with_front_setback(5, 5))  # Output: True

def complies_with_maximum_building_height(height, maximum_height):
    if height <= maximum_height:
        return True
    else:
        return False

print(complies_with_maximum_building_height(25, 20))  # Output: False
print(complies_with_maximum_building_height(15, 20))  # Output: True
print(complies_with_maximum_building_height(20, 20))  # Output: True

building_regulations = {
    "front_setback": {"type": "min", "limit": 5},
    "building_height": {"type": "max", "limit": 20}
}

print(complies_with_front_setback(10, building_regulations["front_setback"]["limit"]))  # Output: True
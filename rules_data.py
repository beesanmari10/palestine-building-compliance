SOURCE_TABLE = "Table 2, p. 205"


def residential_zone(name_ar, coverage, far, floors, height, front, rear, side):
    return {
        "name_ar": name_ar,
        "rules": {
            "max_coverage_pct": {"type": "max", "limit": coverage, "source": SOURCE_TABLE},
            "max_floor_area_ratio_pct": {"type": "max", "limit": far, "source": SOURCE_TABLE},
            "max_floors": {"type": "max", "limit": floors, "source": SOURCE_TABLE},
            "max_height_m": {"type": "max", "limit": height, "source": SOURCE_TABLE},
            "min_front_setback_m": {"type": "min", "limit": front, "source": SOURCE_TABLE},
            "min_rear_setback_m": {"type": "min", "limit": rear, "source": SOURCE_TABLE},
            "min_side_setback_m": {"type": "min", "limit": side, "source": SOURCE_TABLE},
            "min_garden_pct": {"type": "min", "limit": 10, "source": "Art. 20(1), p. 184"},
        },
    }


RULES = {
    "residential_a": residential_zone("سكن أ", 36, 180, 5, 18, 5, 5, 4),
    "residential_b": residential_zone("سكن ب", 42, 210, 5, 18, 5, 4, 3),
    "residential_c": residential_zone("سكن ج", 48, 240, 5, 18, 4, 4, 3),
    "residential_d": residential_zone("سكن د", 52, 260, 5, 15, 3, 3, 3),
}
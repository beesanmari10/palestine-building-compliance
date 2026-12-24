RULES = {
    "residential_a": {
        "name_ar": "سكن أ",
        "rules": {
            "max_coverage_pct": {"type": "max", "limit": 36, "source": "Table 2, p. 205"},
            "max_floor_area_ratio_pct": {"type": "max", "limit": 180, "source": "Table 2, p. 205"},
            "max_floors": {"type": "max", "limit": 5, "source": "Table 2, p. 205"},
            "max_height_m": {"type": "max", "limit": 18, "source": "Table 2, p. 205"},
            "min_front_setback_m": {"type": "min", "limit": 5, "source": "Table 2, p. 205"},
            "min_rear_setback_m": {"type": "min", "limit": 5, "source": "Table 2, p. 205"},
            "min_side_setback_m": {"type": "min", "limit": 4, "source": "Table 2, p. 205"},
            "min_garden_pct": {"type": "min", "limit": 10, "source": "Art. 20(1), p. 184"},
        },
    },
}
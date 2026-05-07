def register_waste(name: str, category: str, weight: float) -> dict:
    valid_categories = ["organic", "recyclable", "hazardous", "general"]
    category = category.lower().strip()

    if category not in valid_categories:
        print(f"  ⚠ Invalid category '{category}'. Defaulting to 'general'.")
        category = "general"

    if weight <= 0:
        print("  ⚠ Weight must be positive. Setting to 0.1 kg.")
        weight = 0.1

    record = {
        "name": name,
        "category": category,
        "weight": round(weight, 2),
        "status": "registered"
    }
    return record


def calculate_collection_fee(weight: float, is_hazardous: bool) -> float:
    BASE_RATE = 10.0        # ₹ per kg for normal waste
    HAZARDOUS_RATE = 25.0   # ₹ per kg for hazardous waste
    MINIMUM_FEE = 50.0

    if is_hazardous:
        fee = weight * HAZARDOUS_RATE
    else:
        fee = weight * BASE_RATE

    fee = max(fee, MINIMUM_FEE)
    return round(fee, 2)


def schedule_pickup(area: str, date: str) -> tuple:
    import random

    time_slots = [
        "08:00 AM - 10:00 AM",
        "10:00 AM - 12:00 PM",
        "02:00 PM - 04:00 PM",
        "04:00 PM - 06:00 PM"
    ]

    assigned_slot = random.choice(time_slots)
    confirmation_id = f"PK-{random.randint(1000, 9999)}"

    return (area, date, assigned_slot, confirmation_id)


def get_daily_summary(records: list) -> dict:
    total_weight = 0.0
    category_breakdown = {}

    for record in records:
        total_weight += record.get("weight", 0)
        cat = record.get("category", "unknown")
        category_breakdown[cat] = category_breakdown.get(cat, 0) + 1

    return {
        "total_items": len(records),
        "total_weight": round(total_weight, 2),
        "category_breakdown": category_breakdown
    }


def count_by_category(records: list) -> dict:
   
    weight_by_cat = {}
    for record in records:
        cat = record.get("category", "unknown")
        weight_by_cat[cat] = weight_by_cat.get(cat, 0) + record.get("weight", 0)

    # Round values
    return {k: round(v, 2) for k, v in weight_by_cat.items()}

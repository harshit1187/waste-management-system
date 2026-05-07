def classify_waste(waste_description: str) -> str:
   
    description = waste_description.lower()

    organic_keywords = ["food", "vegetable", "fruit", "garden", "leaf",
                        "compost", "rice", "bread", "meat", "peel"]
    recyclable_keywords = ["plastic", "paper", "glass", "metal", "can",
                           "bottle", "cardboard", "newspaper", "tin", "aluminium"]
    hazardous_keywords = ["battery", "chemical", "paint", "oil", "medical",
                          "syringe", "pesticide", "acid", "bleach", "solvent"]
    ewaste_keywords = ["phone", "laptop", "computer", "circuit", "cable",
                       "charger", "monitor", "keyboard", "printer", "tablet"]

    for keyword in organic_keywords:
        if keyword in description:
            return "organic"

    for keyword in recyclable_keywords:
        if keyword in description:
            return "recyclable"

    for keyword in hazardous_keywords:
        if keyword in description:
            return "hazardous"

    for keyword in ewaste_keywords:
        if keyword in description:
            return "e-waste"

    return "general"


def calculate_recycling_rate(recyclable_count: int, total_count: int) -> float:
    
    if total_count <= 0:
        return 0.0

    rate = (recyclable_count / total_count) * 100
    return round(rate, 2)


def check_capacity(current_load: float, max_capacity: float) -> bool:
    
    if max_capacity <= 0:
        return False
    return current_load < max_capacity


def generate_report(records: list) -> dict:
    total_weight = 0.0
    categories = {}
    recyclable_weight = 0.0
    for rec in records:
        w = rec.get("weight", 0)
        cat = rec.get("category", "general")
        total_weight += w
        categories[cat] = categories.get(cat, 0) + w
        if cat == "recyclable":
            recyclable_weight += w

    # Round category weights
    categories = {k: round(v, 2) for k, v in categories.items()}

    recyclable_pct = 0.0
    if total_weight > 0:
        recyclable_pct = round((recyclable_weight / total_weight) * 100, 2)

    # Generate recommendations
    recommendations = []
    if recyclable_pct < 30:
        recommendations.append("Increase recycling awareness campaigns.")
    if "hazardous" in categories:
        recommendations.append("Ensure hazardous waste is processed in certified facilities.")
    if total_weight > 50:
        recommendations.append("Consider expanding facility capacity.")
    if "organic" in categories:
        recommendations.append("Explore composting initiatives for organic waste.")
    if not recommendations:
        recommendations.append("Waste management operations are efficient. Keep it up!")

    return {
        "total_records": len(records),
        "total_weight": round(total_weight, 2),
        "categories": categories,
        "recyclable_percentage": recyclable_pct,
        "recommendations": recommendations
    }

def estimate_decomposition(category: str) -> tuple:
    decomposition_data = {
        "organic": ("Organic waste decomposes naturally", 30),
        "recyclable": ("Recyclable materials take long to decompose if not recycled", 365),
        "hazardous": ("Hazardous waste requires special treatment and may persist", 3650),
        "e-waste": ("E-waste contains toxic materials and persists indefinitely", 36500),
        "general": ("General waste has moderate decomposition time", 180),
    }

    category = category.lower().strip()
    return decomposition_data.get(category,
                                  ("Unknown category – decomposition time uncertain", 0))

from waste_management import waste_collection, waste_processing

def print_header(title):
    """Print a styled section header."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def print_subheader(title):
    """Print a styled sub-section header."""
    print(f"\n--- {title} ---")

def waste_registration_demo():
    print_header("MODULE 1: WASTE COLLECTION")
    print_subheader("1. Waste Registration")

    records = []
    n = int(input("\nHow many waste items do you want to register? "))

    for i in range(1, n + 1):
        print(f"\n  -- Waste Item #{i} --")
        name = input("  Enter waste name/description : ")
        category = input("  Enter category (organic/recyclable/hazardous/general) : ")
        weight = float(input("  Enter weight in kg : "))

        record = waste_collection.register_waste(name, category, weight)
        records.append(record)
        print(f"  ✅ Registered: {record}")

    return records


def fee_calculation_demo(records):
    print_subheader("2. Collection Fee Calculation")

    total_fee = 0.0
    for rec in records:
        is_hazardous = rec["category"] == "hazardous"
        fee = waste_collection.calculate_collection_fee(rec["weight"], is_hazardous)
        total_fee += fee
        print(f"  Item: {rec['name']:20s} | Weight: {rec['weight']:6.2f} kg | "
              f"Hazardous: {str(is_hazardous):5s} | Fee: ₹{fee:.2f}")

    print(f"\n  💰 Total Collection Fee: ₹{total_fee:.2f}")
    return total_fee


def pickup_scheduling_demo():
    print_subheader("3. Pickup Scheduling")

    area = input("\n  Enter your area/locality : ")
    date = input("  Enter pickup date (DD-MM-YYYY) : ")

    result = waste_collection.schedule_pickup(area, date)
    print(f"\n  📋 Pickup Scheduled!")
    print(f"     Area            : {result[0]}")
    print(f"     Date            : {result[1]}")
    print(f"     Time Slot       : {result[2]}")
    print(f"     Confirmation ID : {result[3]}")

    return result


def daily_summary_demo(records):
    print_subheader("4. Daily Summary ")

    summary = waste_collection.get_daily_summary(records)
    print(f"\n  📊 Daily Summary:")
    print(f"     Total Items  : {summary['total_items']}")
    print(f"     Total Weight : {summary['total_weight']} kg")
    print(f"     Category Breakdown : {summary['category_breakdown']}")

    print_subheader("5. Weight by Category")
    weight_by_cat = waste_collection.count_by_category(records)
    for cat, weight in weight_by_cat.items():
        print(f"     {cat:15s} : {weight:.2f} kg")

    return summary


def classification_demo(records):
    print_header("MODULE 2: WASTE PROCESSING")
    print_subheader("1. Waste Classification")

    for rec in records:
        classified = waste_processing.classify_waste(rec["name"])
        print(f"  Item: {rec['name']:25s} → Classified as: {classified}")


def recycling_rate_demo(records):
    print_subheader("2. Recycling Rate Calculation")

    total = len(records)
    recyclable = sum(1 for r in records if r["category"] == "recyclable")

    rate = waste_processing.calculate_recycling_rate(recyclable, total)
    print(f"\n  Total Items       : {total}")
    print(f"  Recyclable Items  : {recyclable}")
    print(f"  ♻️  Recycling Rate : {rate}%")

    return rate


def capacity_check_demo():
    print_subheader("3. Facility Capacity Check")

    current = float(input("\n  Enter current facility load (in tonnes) : "))
    maximum = float(input("  Enter maximum facility capacity (in tonnes) : "))

    has_capacity = waste_processing.check_capacity(current, maximum)

    if has_capacity:
        remaining = maximum - current
        print(f"  ✅ Facility has capacity. Remaining: {remaining:.2f} tonnes")
    else:
        print(f"  ❌ Facility is at FULL capacity! No more waste can be accepted.")

    return has_capacity


def report_generation_demo(records):
    print_subheader("4. Processing Report (list[dict] → dict)")

    report = waste_processing.generate_report(records)

    print(f"\n  📄 WASTE PROCESSING REPORT")
    print(f"  {'─' * 40}")
    print(f"  Total Records          : {report['total_records']}")
    print(f"  Total Weight           : {report['total_weight']} kg")
    print(f"  Recyclable Percentage  : {report['recyclable_percentage']}%")
    print(f"  Categories:")
    for cat, weight in report["categories"].items():
        print(f"    • {cat:15s} : {weight:.2f} kg")
    print(f"  Recommendations:")
    for rec in report["recommendations"]:
        print(f"    → {rec}")

    return report


def decomposition_demo(records):
    print_subheader("5. Decomposition Estimation (str → tuple)")

    seen_categories = set()
    for rec in records:
        cat = rec["category"]
        if cat not in seen_categories:
            seen_categories.add(cat)
            desc, days = waste_processing.estimate_decomposition(cat)
            print(f"  {cat:15s} → {desc} (~{days} days)")
# ──────────────────────────────────────────────────────────────
#  MAIN PROGRAM
# ──────────────────────────────────────────────────────────────
def main():
    print("╔══════════════════════════════════════════════════════════╗")
    print("║        🗑️  WASTE MANAGEMENT SYSTEM  🗑️                    ║")
    print("║          Package: waste_management                       ║")
    print("╚══════════════════════════════════════════════════════════╝")

    # --- MODULE 1: waste_collection ---
    records = waste_registration_demo()       # str, float → dict
    fee_calculation_demo(records)             # float, bool → float
    pickup_scheduling_demo()                  # str, str → tuple
    daily_summary_demo(records)               # list[dict] → dict

    # --- MODULE 2: waste_processing ---
    classification_demo(records)              # str → str
    recycling_rate_demo(records)              # int, int → float
    capacity_check_demo()                     # float, float → bool
    report_generation_demo(records)           # list[dict] → dict
    decomposition_demo(records)               # str → tuple

    print_header("PROGRAM COMPLETE")
    print("  Thank you for using the Waste Management System! 🌿")
    print()


if __name__ == "__main__":
    main()

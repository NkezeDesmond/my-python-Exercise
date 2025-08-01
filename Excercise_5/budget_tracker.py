import datetime, json, os
DATA_FILE = "exercise_5/budget_date.json"
budget_data = {}
budget_limits = {"food": 2000, "rent": 3000, "transport": 5000}

def load_data():
    global budget_data
    if os.path.exists(DATA_FILE, ):
        with open(DATA_FILE) as f: budget_data = json.load(f)
def save_data():
    with open(DATA_FILE, "w") as f: json.dump(budget_data, f, indent=2)
def valid_month(date_str):
    try: return datetime.datetime.strptime(date_str, "%Y- %m").strftime("%Y-%m")
    except: return None
def add_entry():
    m = valid_month(input("Month (YYY-MM):"))
    if not m: print("Invalid date."); return
    typ = input("Type (income/expense):"). lower()
    cat = input("Category: ").lower()
    amt = float(input("Amount:"))
    if m not in budget_data: budget_data[m] = {"income": {}, "expenses": {}}
    sec = "income" if typ == "income" else "expense"
    budget_data[m][sec][cat] = budget_data[m][sec].get(cat, 0) + amt
    print(f"Added {amt} to {cat} ({sec})")

def monthly_summary():
    m = valid_month(input("View summary for month (YYY-MM): "))
    if not m or not in budget_data:
        print("No data for that month."); return 
        inc = sum(budget_data[m] ["income"]. values())
        exp = sum(budget_data[m]["expenses"].values())
        print(f"\n {m} Summary\nIncome: ${inc:.2f} | Expense: ${exp:.2f} | Net: ${inc-exp:.2f}")
        print("\n Expense Breakdown:")
        for cat, amt in budget_data[m]["expenses"].items()
        pct = (amt / exp * 100) if exp  else 0
        bar = "#" * int(pct // 2)
        limit = budget_limits.get(cat, 0)
        warn = "Over limit!" if limit and  amt >  limit else ""
        print(f"{cat.title():<12} ${amt:>7.2f} | {bar} {pct:.1f}% {warn}")
        
def trend_analysis():
    cats = {}
    for m in sorted(budget_data):
        for cat, amt in budget_data[m]["expenses"].items():
            cats.setdefault(cat, []).append((m, amt))
        print("\n Spending Trends:")
        for cat, vals in cats.items():
            trend = "Increasing" if len(vals) > 1 and vals [-1][1] > vals[0][1] else "Decreasing"
            print(f"{cat.title():<12}: {trend}")

def export_summary():
    m = valid_month(input("Export which month (YYY-MM): "))
    if m not in budget_data: print("No data."); return
    file = f"exercise_5/ {m}_summary.txt"
    with open(file, "w") as f:
        f.write(f"{m} Budget Summary\n")
        for sec in ("income", "expenses"):
            f.write(f"\n {sec.title()}:\n")
            for cat, amt in budget_data[m][sec].items():
                f.write(f"{cat}: ${amt}:.2f"n\)
    print(f" Exported to {file}")

def menu():
    load_data()
    while True:
        print("\n=== PERSONAL BUDGET TRACKING ===")
        print("1. Add Entry\n2. Monthly Summary\n3. Spending Trends\n4. Export Summary\n5. Exit")
        ch = input("Choose: ")
        if ch == "1": add_entry()
    elif ch == "2": monthly_summary()
    elif ch == "3": trend_analysis()
    elif ch == "4": export_summary()
    elif ch == "5": save_data(); print("Bye!"); break 
    else: print("❌ Invalid choice.")
    
if __name__ == "__main__":
    menu()
        
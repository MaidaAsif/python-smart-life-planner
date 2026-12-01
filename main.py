from pathlib import Path
from models import Trip
from services.trip_planner import TripPlanner
from services.budget_manager import MonthlyBudgetManager
from services.report_generator import ReportGenerator
from utils.data_manager import DataManager
from utils.validators import positive_integer, positive_number, validate_email
from pdf.pdf_generator import PDFReportGenerator

BASE = Path(__file__).resolve().parent

def input_int(prompt, minimum=1, maximum=None):
    while True:
        try: return positive_integer(input(prompt), prompt.strip(), minimum, maximum)
        except ValueError as exc: print(f"Invalid input: {exc}")

def input_money(prompt):
    while True:
        try: return positive_number(input(prompt), prompt.strip())
        except ValueError as exc: print(f"Invalid input: {exc}")

def load_developer():
    import json
    path = BASE / "config" / "developer.json"
    try:
        with path.open(encoding="utf-8") as f: data = json.load(f)
    except (OSError, ValueError): data = {}
    return {
        "developer_name": data.get("developer_name") or "Developer not configured",
        "github_username": data.get("github_username") or "not configured",
        "email": data.get("email") if validate_email(data.get("email", "")) else "not configured"
    }

def trip_menu(planner, data_manager, pdf):
    while True:
        print("\n--- PAKISTAN TRIP PLANNER ---")
        print("1. Create and calculate trip\n2. View saved trips\n3. Return")
        choice = input("Select: ").strip()
        if choice == "1":
            for d in planner.destinations: print(f"- {d.name} ({d.category})")
            try:
                trip = planner.create_trip(
                    destination=input("Destination: "),
                    departure_city=input("Departure city: "),
                    budget=input_int("Available budget (PKR): "),
                    travellers=input_int("Travellers (1-100): ", 1, 100),
                    days=input_int("Days (1-60): ", 1, 60),
                    nights=input_int("Nights (0-60): ", 0, 60),
                    travel_category=input("Travel category (Budget/Standard/Premium): ").title(),
                    transport_preference=input("Transport preference (e.g. Bus): ").title(),
                    accommodation_preference=input("Accommodation preference (Budget/Standard/Premium): ").title()
                )
                if trip.nights > trip.days: raise ValueError("Nights cannot exceed days.")
                print("\nCost breakdown:")
                for key, value in trip.cost_breakdown.items():
                    print(f"{key.replace('_',' ').title()}: {value:,.2f}" if isinstance(value, (int,float)) else f"{key}: {value}")
                print("Feasibility:", trip.feasibility_status)
                if trip.feasibility_status == "Over Budget":
                    print(f"Shortage: PKR {trip.cost_breakdown['shortage']:,.2f}")
                    print("Calculated feasible alternatives:")
                    for item in planner.alternatives(trip)[:8]: print(item)
                    print("Increase budget by at least:", f"PKR {trip.cost_breakdown['shortage']:,.2f}")
                else:
                    if input("Review complete. Confirm and save this plan? (y/n): ").lower() == "y":
                        planner.confirm_trip(trip)
                        print("Trip confirmed and saved.")
                        if input("Generate PDF now? (y/n): ").lower() == "y":
                            summary = ReportGenerator().trip_summary(trip, planner.itinerary(trip), load_developer())
                            print("PDF created:", pdf.trip_pdf(summary))
                    else: print("Plan not confirmed; nothing saved.")
            except (ValueError, KeyError) as exc: print("Unable to create trip:", exc)
        elif choice == "2":
            for item in data_manager.load_trips(): print(item)
        elif choice == "3": return
        else: print("Invalid menu option.")

def budget_menu(manager, pdf):
    while True:
        print("\n--- MONTHLY BUDGET MANAGER ---")
        print("1. Create budget\n2. Add expense\n3. View budget summary\n4. Generate PDF\n5. Return")
        choice = input("Select: ").strip()
        try:
            if choice == "1":
                kind = input("Budget type (1 Home & Kitchen / 2 Personal Finance): ").strip()
                kind = {"1":"Home & Kitchen", "2":"Personal Finance"}.get(kind)
                if not kind: raise ValueError("Invalid budget type.")
                budget = manager.create_budget(input_money("Monthly available amount (PKR): "),
                    input("Budget month (YYYY-MM): "), kind)
                print("Budget created:", budget)
                for category in budget.planned_categories:
                    amount = input_money(f"Planned amount for {category} (0 allowed): ") if input(f"Set planned amount for {category}? (y/n): ").lower()=="y" else 0
                    budget.update_category(category, amount)
                manager.save()
            elif choice == "2":
                if not manager.budgets: print("Create a budget first."); continue
                for i,b in enumerate(manager.budgets): print(i+1, b)
                b = manager.budgets[input_int("Budget number: ")-1]
                print("Categories:", ", ".join(b.planned_categories))
                manager.add_expense(b, input("Category: "), input_money("Amount (PKR): "),
                                    input("Description: "), input("Date (YYYY-MM-DD): "))
                print("Expense saved.")
            elif choice == "3":
                for b in manager.budgets:
                    print("\n", b)
                    print("Planned:", b.total_planned(), "Actual:", b.total_actual(),
                          "Remaining:", b.remaining_balance(), "Savings %:", round(b.savings_percentage(),2))
                    print("Overspending:", b.overspending_categories())
            elif choice == "4":
                if not manager.budgets: print("No budgets available."); continue
                for i,b in enumerate(manager.budgets): print(i+1, b)
                b = manager.budgets[input_int("Budget number: ")-1]
                summary = ReportGenerator().budget_summary(b, load_developer())
                print("PDF created:", pdf.budget_pdf(summary))
            elif choice == "5": return
            else: print("Invalid menu option.")
        except (ValueError, IndexError, KeyError) as exc: print("Unable to complete operation:", exc)

def main():
    print("="*55 + "\n             SMART LIFE PLANNER\n Pakistan Trip Planner & Monthly Budget Manager\n" + "="*55)
    data = DataManager(BASE)
    planner = TripPlanner(data.load_destinations(), data)
    manager = MonthlyBudgetManager(data)
    try: manager.load()
    except (ValueError, KeyError) as exc: print("Saved budget data could not be loaded:", exc)
    pdf = PDFReportGenerator(BASE / "reports")
    while True:
        print("\nMAIN MENU\n1. Pakistan Trip Planner\n2. Monthly Budget Manager\n3. View Previous Reports\n4. Developer Information\n5. Exit")
        choice = input("Select: ").strip()
        if choice == "1": trip_menu(planner, data, pdf)
        elif choice == "2": budget_menu(manager, pdf)
        elif choice == "3":
            for path in sorted((BASE/"reports").glob("*.pdf")): print(path.name)
            if not list((BASE/"reports").glob("*.pdf")): print("No reports generated yet.")
        elif choice == "4": print(load_developer())
        elif choice == "5": print("Thank you for using Smart Life Planner."); break
        else: print("Invalid menu option. Please choose 1-5.")

if __name__ == "__main__":
    main()

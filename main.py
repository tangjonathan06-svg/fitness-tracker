from datetime import date
from database import setup_database, add_workout, add_goal, get_goals
from analyze import (
    weekly_summary,
    progress_tracker,
    show_personal_records,
    export_report,
    workout_stats
)

def log_workout():
    print("\n--- Log Workout ---")
    today = str(date.today())
    workout_date = input(f"Date (YYYY-MM-DD) [default: {today}]: ").strip() or today
    exercise = input("Exercise (e.g. Bench Press): ").strip()
    muscle_group = input("Muscle Group (e.g. Chest, Back, Legs): ").strip()
    sets = int(input("Sets: "))
    reps = int(input("Reps: "))
    weight = float(input("Weight (lbs): "))
    add_workout(workout_date, exercise, muscle_group, sets, reps, weight)

def set_goal():
    print("\n--- Set Goal ---")
    exercise = input("Exercise: ").strip()
    target = float(input("Target weight (lbs): "))
    add_goal(exercise, target, str(date.today()))

def view_goals():
    goals = get_goals()
    if not goals:
        print("No goals set yet.")
        return
    print("\n--- Your Goals ---")
    for g in goals:
        print(f"  {g[1]}: {g[2]} lbs (set on {g[3]})")

def main():
    setup_database()
    print("\n💪 Fitness Tracker")

    menu = {
        "1": ("Log a workout",         log_workout),
        "2": ("View personal records",  show_personal_records),
        "3": ("Weekly summary",         weekly_summary),
        "4": ("Track exercise progress",lambda: progress_tracker(input("Exercise name: "))),
        "5": ("Overall stats",          workout_stats),
        "6": ("Set a goal",             set_goal),
        "7": ("View goals",             view_goals),
        "8": ("Export report to CSV",   export_report),
        "9": ("Quit",                   None),
    }

    while True:
        print("\n--- Menu ---")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")

        choice = input("\nChoose an option: ").strip()

        if choice == "9":
            print("Goodbye!")
            break
        elif choice in menu:
            _, action = menu[choice]
            action()
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()

import pandas as pd
import numpy as np
from database import get_all_workouts, get_personal_records

COLUMNS = ["id", "date", "exercise", "muscle_group", "sets", "reps", "weight"]

def load_data():
    rows = get_all_workouts()
    if not rows:
        print("No workout data found.")
        return None
    df = pd.DataFrame(rows, columns=COLUMNS)
    df["date"] = pd.to_datetime(df["date"])
    df["volume"] = df["sets"] * df["reps"] * df["weight"]
    return df

def one_rep_max(weight, reps):
    """Epley formula: weight * (1 + reps / 30)"""
    return round(weight * (1 + reps / 30), 2)

def weekly_summary():
    df = load_data()
    if df is None:
        return
    df["week"] = df["date"].dt.isocalendar().week
    summary = df.groupby(["week", "muscle_group"])["volume"].sum().reset_index()
    summary.columns = ["Week", "Muscle Group", "Total Volume (lbs)"]
    print("\n--- Weekly Volume by Muscle Group ---")
    print(summary.to_string(index=False))

def progress_tracker(exercise):
    df = load_data()
    if df is None:
        return
    df_ex = df[df["exercise"].str.lower() == exercise.lower()].sort_values("date")
    if df_ex.empty:
        print(f"No data found for: {exercise}")
        return

    weights = df_ex["weight"].values
    trend = np.polyfit(range(len(weights)), weights, 1)
    direction = "📈 Improving" if trend[0] > 0 else "📉 Declining" if trend[0] < 0 else "➡️ Steady"

    print(f"\n--- Progress: {exercise} ---")
    print(df_ex[["date", "sets", "reps", "weight"]].to_string(index=False))
    print(f"\nTrend: {direction} (slope: {round(trend[0], 2)} lbs/session)")

    latest = df_ex.iloc[-1]
    orm = one_rep_max(latest["weight"], latest["reps"])
    print(f"Estimated 1-Rep Max (latest session): {orm} lbs")

def show_personal_records():
    records = get_personal_records()
    if not records:
        print("No records yet.")
        return
    df = pd.DataFrame(records, columns=["Exercise", "Max Weight (lbs)", "Date"])
    print("\n--- Personal Records ---")
    print(df.to_string(index=False))

def export_report():
    df = load_data()
    if df is None:
        return
    df.to_csv("workout_report.csv", index=False)
    print("Report exported to workout_report.csv")

def workout_stats():
    df = load_data()
    if df is None:
        return
    print("\n--- Overall Stats ---")
    print(f"Total sessions logged : {len(df)}")
    print(f"Unique exercises      : {df['exercise'].nunique()}")
    print(f"Total volume lifted   : {np.sum(df['volume'].values):,.0f} lbs")
    print(f"Average weight per set: {np.mean(df['weight'].values):.1f} lbs")
    print(f"Std deviation (weight): {np.std(df['weight'].values):.1f} lbs")

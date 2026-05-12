import sqlite3

DB_NAME = "fitness.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def setup_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            exercise TEXT NOT NULL,
            muscle_group TEXT NOT NULL,
            sets INTEGER NOT NULL,
            reps INTEGER NOT NULL,
            weight REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            exercise TEXT NOT NULL,
            target_weight REAL NOT NULL,
            created_date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()
    print("Database ready.")

def add_workout(date, exercise, muscle_group, sets, reps, weight):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO workouts (date, exercise, muscle_group, sets, reps, weight)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (date, exercise, muscle_group, sets, reps, weight))
    conn.commit()
    conn.close()
    print(f"Logged: {exercise} on {date}")

def get_all_workouts():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM workouts ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_personal_records():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT exercise, MAX(weight) as max_weight, date
        FROM workouts
        GROUP BY exercise
        ORDER BY max_weight DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def add_goal(exercise, target_weight, created_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO goals (exercise, target_weight, created_date)
        VALUES (?, ?, ?)
    """, (exercise, target_weight, created_date))
    conn.commit()
    conn.close()
    print(f"Goal set: {exercise} → {target_weight} lbs")

def get_goals():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM goals")
    rows = cursor.fetchall()
    conn.close()
    return rows

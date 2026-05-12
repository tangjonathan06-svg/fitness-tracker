# 💪 Fitness Tracker

A command-line fitness tracker built with Python, pandas, NumPy, and SQLite. Log workouts, track progress, view personal records, and export reports.

## Features

- Log exercises with sets, reps, and weight
- Track progress over time with trend analysis
- View personal records (heaviest lift per exercise)
- Weekly volume summary by muscle group
- Estimated 1-rep max using the Epley formula
- Set and view personal goals
- Export full workout history to CSV

## Tech Stack

| Tool | Usage |
|------|-------|
| Python | Core logic, CLI menu |
| SQLite | Store workout and goal data |
| pandas | Data manipulation and summaries |
| NumPy | Stats: trends, averages, std deviation |

## Setup

1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/fitness-tracker.git
cd fitness-tracker
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Run the app
```bash
python main.py
```

## Usage

```
💪 Fitness Tracker

--- Menu ---
  1. Log a workout
  2. View personal records
  3. Weekly summary
  4. Track exercise progress
  5. Overall stats
  6. Set a goal
  7. View goals
  8. Export report to CSV
  9. Quit
```

## Project Structure

```
fitness-tracker/
├── database.py       # SQLite schema and queries
├── analyze.py        # pandas + NumPy analysis
├── main.py           # CLI entry point
├── requirements.txt
└── README.md
```

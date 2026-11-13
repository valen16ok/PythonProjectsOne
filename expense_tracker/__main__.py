from pathlib import Path
from expense_tracker.cli import main

main(Path(__file__).resolve().parent.parent / "expenses.csv")
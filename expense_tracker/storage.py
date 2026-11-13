import csv

def load_expenses(path):
    expenses = []
    try:
        with open(path,"r", newline="") as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    expenses.append({"description" : row[0],"amount" : float(row[1]),  "category" : row[2]})

    except FileNotFoundError:
        pass
    return expenses

def save_expenses(expenses,path):
    with open(path,"w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["description","amount","category"])
        for expense in expenses:
            writer.writerow([expense["description"],expense["amount"],expense["category"]])




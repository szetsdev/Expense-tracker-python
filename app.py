from flask import Flask, render_template, request, redirect, url_for
import json
from datetime import datetime

app = Flask(__name__)

#-------------------JSON DEF------------------------------

def load_expenses():
    try:
        with open("expenses.json","r") as f:
            return json.load(f)
    except FileNotFoundError:
        return[]
    except json.JSONDecodeError:
        return[]
    
def save_expenses(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)

#------------------Main route--------------

@app.route("/")
@app.route("/dasboard")

def minimalist_dash():
    expenses = load_expenses()

    balance = sum(e["amount"] for e in expenses if e.get("type") == "income") - \
              sum(e["amount"] for e in expenses if e.get("type") == "expense")
    
    total_gastos = sum(e["amount"] for e in expenses if e.get("type") == "expense")
    latest = expenses[-5:] #ultimos 5 gastos

    return render_template("minimalist_dash.html", balance=balance, total_gastos=total_gastos,latest=latest)

#----------------------------------------------new expense

@app.route("/add", methods=["POST"])
def add_expense():
    expenses = load_expenses()

    new_expense ={
        "date": request.form["date"] or datetime.now().strftime("%d/%m/%Y"),
        "category": request.form["category"],
        "description": request.form["description"],
        "amount": float(request.form["amount"]),
        "type": request.form["type"] #"expense" o "income"
    }
    expenses.append(new_expense)
    save_expenses(expenses)

    return redirect(url_for("minimalist_dash"))

#-----------executing
if __name__ == "__main__":
    app.run(debug=True)
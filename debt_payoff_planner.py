"""
Debt Payoff Planner — Snowball vs Avalanche payoff plans.
Stdlib only. Run: python3 debt_payoff_planner.py [--interactive]
"""
import argparse

SAMPLE_DEBTS = [
    {"name": "Credit Card", "balance": 50000, "apr": 36.0, "min_payment": 2000},
    {"name": "Personal Loan", "balance": 120000, "apr": 14.0, "min_payment": 5000},
    {"name": "Student Loan", "balance": 80000, "apr": 9.0, "min_payment": 3000},
]

def simulate(debts, extra_monthly, method="avalanche"):
    debts = [dict(d) for d in debts]
    if method == "snowball":
        debts.sort(key=lambda d: d["balance"])
    else:
        debts.sort(key=lambda d: -d["apr"])
    total_interest, months = 0.0, 0
    order = [d["name"] for d in debts]
    while any(d["balance"] > 0 for d in debts) and months < 600:
        months += 1
        # interest accrues
        for d in debts:
            if d["balance"] > 0:
                interest = d["balance"] * (d["apr"]/100/12)
                d["balance"] += interest
                total_interest += interest
        # minimum payments
        budget = extra_monthly + sum(d["min_payment"] for d in debts if d["balance"] > 0)
        for d in debts:
            if d["balance"] > 0:
                pay = min(d["min_payment"], d["balance"])
                d["balance"] -= pay; budget -= pay
        # extra goes to first debt in order
        for d in debts:
            if budget <= 0: break
            if d["balance"] > 0:
                pay = min(budget, d["balance"]); d["balance"] -= pay; budget -= pay
    return months, total_interest, order

def demo():
    extra = 5000
    print("=== Debt Payoff Planner ===")
    print("Debts: Credit Card Rs 50,000 @36% | Personal Loan Rs 1,20,000 @14% | Student Loan Rs 80,000 @9%")
    print(f"Extra monthly payment: Rs {extra:,}\n")
    for method in ("snowball", "avalanche"):
        months, interest, order = simulate(SAMPLE_DEBTS, extra, method)
        print(f"{method.title():<10} — Debt-free in {months} months, total interest Rs {interest:,.2f}")
        print(f"           Payoff order: {' -> '.join(order)}")
    print("\nAvalanche (highest APR first) usually saves the most interest;")
    print("Snowball (smallest balance first) gives quicker wins for motivation.")

def interactive():
    print("Enter debts (blank name to finish):")
    debts = []
    while True:
        name = input("Debt name: ").strip()
        if not name: break
        debts.append({"name": name, "balance": float(input("  Balance (Rs): ")),
                      "apr": float(input("  APR (%): ")), "min_payment": float(input("  Min payment (Rs): "))})
    extra = float(input("Extra monthly payment (Rs): ") or 0)
    for m in ("snowball", "avalanche"):
        months, interest, order = simulate(debts, extra, m)
        print(f"{m.title()}: {months} months, interest Rs {interest:,.2f}, order: {' -> '.join(order)}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--interactive", action="store_true"); a = ap.parse_args()
    interactive() if a.interactive else demo()

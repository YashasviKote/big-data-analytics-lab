import json
from datetime import datetime

PORTFOLIO_FILE = "Portfolios.json"
LOG_FILE = "Ledger_Logs.json"

# Initial portfolio records
portfolios = [
    {
        "portfolio_id": "P1001",
        "client_name": "Client A",
        "cash_balance": 50000,
        "holdings": [
            {"asset_type": "stock", "ticker": "ABC", "quantity": 10}
        ]
    },
    {
        "portfolio_id": "P1002",
        "client_name": "Client B",
        "cash_balance": 20000,
        "holdings": [
            {
                "asset_type": "bond",
                "issuer": "XYZ",
                "maturity_date": "2029-12-31",
                "face_value": 10000
            }
        ]
    }
]

# Create portfolio and ledger files
with open(PORTFOLIO_FILE, "w") as f:
    json.dump(portfolios, f, indent=4)

with open(LOG_FILE, "w") as f:
    json.dump([], f, indent=4)

print("Portfolio and ledger collections created successfully.")

# Transfer details
amount = 5000
transaction_id = "TXN1001"

# Read portfolio data
with open(PORTFOLIO_FILE, "r") as f:
    portfolios = json.load(f)

with open(LOG_FILE, "r") as f:
    logs = json.load(f)

# Keep original data for rollback if transfer fails
original_portfolios = json.loads(json.dumps(portfolios))
original_logs = json.loads(json.dumps(logs))

try:
    # Find source and target portfolios
    source = next(
        (p for p in portfolios if p["portfolio_id"] == "P1001"),
        None
    )

    target = next(
        (p for p in portfolios if p["portfolio_id"] == "P1002"),
        None
    )

    if source is None:
        raise Exception("Source portfolio not found")

    if target is None:
        raise Exception("Target portfolio not found")

    if source["cash_balance"] < amount:
        raise Exception("Insufficient balance")

    # Debit source portfolio
    source["cash_balance"] -= amount

    # Credit target portfolio
    target["cash_balance"] += amount

    # Insert audit log
    logs.append({
        "transaction_id": transaction_id,
        "from_portfolio": "P1001",
        "to_portfolio": "P1002",
        "amount": amount,
        "status": "COMPLETED",
        "timestamp": datetime.now().isoformat()
    })

    # Save both files after successful operations
    with open(PORTFOLIO_FILE, "w") as f:
        json.dump(portfolios, f, indent=4)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

    print("\nTransfer completed successfully.")

except Exception as error:
    # Restore original data
    portfolios = original_portfolios
    logs = original_logs

    with open(PORTFOLIO_FILE, "w") as f:
        json.dump(portfolios, f, indent=4)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

    print("\nTransfer failed:", error)

# Display portfolio balances
print("\n=== Portfolio Balances ===")

for portfolio in portfolios:
    print(
        portfolio["portfolio_id"],
        "- Balance: Rs.",
        portfolio["cash_balance"]
    )

# Display audit trail
print("\n=== Transaction Audit Trail ===")

for log in logs:
    print(log)

print("\nProgram 5 completed successfully!")

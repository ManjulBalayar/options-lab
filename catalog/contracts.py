from datetime import date

CONTRACTS = [
    {
        "id": 101,
        "stock": "AAPL",
        "option": "call",
        "strike": 190,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
        "current_price": 188,
    },
    {
        "id": 102,
        "stock": "NVDA",
        "option": "put",
        "strike": 140,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
        "current_price": 135,
    },
    {
        "id": 103,
        "stock": "GOOGL",
        "option": "call",
        "strike": 292,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
        "current_price": 300,
    },
    {
        "id": 105,
        "stock": "AGX",
        "option": "put",
        "strike": 200,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
        "current_price": 198,
    },
    {
        "id": 106,
        "stock": "MSFT",
        "option": "call",
        "strike": 400,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
        "current_price": 400,
    },
]

POSITIONS = [
    {
        "contract_id": 101,
        "side": "long",
        "quantity": 3,
        "premium": 3.50,
    },
    {
        "contract_id": 103,
        "side": "short",
        "quantity": 4,
        "premium": 4.20,
    },
    {
        "contract_id": 102,
        "side": "short",
        "quantity": 2,
        "premium": 4.10,
    },
    {
        "contract_id": 106,
        "side": "long",
        "quantity": 1,
        "premium": 0,
    },
]

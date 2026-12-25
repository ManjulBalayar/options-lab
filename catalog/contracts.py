from datetime import date

CONTRACTS = [
    {
        "id": 101,
        "stock": "AAPL",
        "option": "call",
        "strike": 190,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
    },
    {
        "id": 102,
        "stock": "NVDA",
        "option": "put",
        "strike": 140,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
    },
    {
        "id": 103,
        "stock": "GOOGL",
        "option": "call",
        "strike": 292,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
    },
    {
        "id": 105,
        "stock": "AGX",
        "option": "put",
        "strike": 200,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
    },
    # premium of 0 is allowed; cash premium is simply 0
    {
        "id": 106,
        "stock": "MSFT",
        "option": "call",
        "strike": 400,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
    },
    # invalid: strike must be greater than 0
    {
        "id": 104,
        "stock": "AMD",
        "option": "call",
        "strike": 0,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
    },
    # invalid: strike cannot be negative
    {
        "id": 107,
        "stock": "TSLA",
        "option": "put",
        "strike": -50,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
    },
    # invalid: option type must be "call" or "put"
    {
        "id": 108,
        "stock": "META",
        "option": "banana",
        "expiration_date": date(2027, 1, 16),
        "strike": 500,
        "multiplier": 100,
    },
    # invalid: stock ticker cannot be empty
    {
        "id": 109,
        "stock": "",
        "option": "call",
        "strike": 100,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 100,
    },
    # invalid: multiplier must be greater than 0
    {
        "id": 110,
        "stock": "AMZN",
        "option": "put",
        "strike": 180,
        "expiration_date": date(2027, 1, 16),
        "multiplier": 0,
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
    # invalid: contract 104 has strike 0
    {
        "contract_id": 104,
        "side": "long",
        "quantity": 4,
        "premium": 4.10,
    },
    # invalid: quantity must be greater than 0, premium cannot be negative
    {
        "contract_id": 105,
        "side": "long",
        "quantity": 0,
        "premium": -4,
    },
    # invalid: side must be "long" or "short"
    {
        "contract_id": 101,
        "side": "buy",
        "quantity": 1,
        "premium": 3.50,
    },
    # invalid: contract_id 999 does not exist
    {
        "contract_id": 999,
        "side": "short",
        "quantity": 2,
        "premium": 1.25,
    },
    # invalid: quantity cannot be negative
    {
        "contract_id": 102,
        "side": "long",
        "quantity": -1,
        "premium": 4.10,
    },
]

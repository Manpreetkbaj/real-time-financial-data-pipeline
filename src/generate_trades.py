import argparse, json, random
from datetime import datetime, timezone
from models import Trade

SYMBOLS = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "TSLA"]

def generate_trade(i: int) -> Trade:
    return Trade(
        trade_id=f"TRD-{100000+i}",
        event_time=datetime.now(timezone.utc),
        symbol=random.choice(SYMBOLS),
        side=random.choice(["BUY", "SELL"]),
        quantity=random.randint(1, 1000),
        price=round(random.uniform(25, 500), 2),
    )

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=5)
    args = parser.parse_args()
    for i in range(args.count):
        t = generate_trade(i)
        print(json.dumps(t.model_dump(mode="json")))

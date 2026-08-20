from datetime import datetime
from pydantic import BaseModel, Field

class Trade(BaseModel):
    trade_id: str
    event_time: datetime
    symbol: str = Field(min_length=1, max_length=10)
    side: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)
    currency: str = "USD"

    @property
    def notional(self) -> float:
        return round(self.quantity * self.price, 2)

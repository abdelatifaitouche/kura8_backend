@dataclass(frozen=True)
class Price:
    amount: float
    currency: Currency = Currency.DZD

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("Price must be positive")
        if not isinstance(self.currency, Currency):
            raise ValueError("Invalid Currency")
class CoffeeOrder:
    BASES = {
        "espresso": 200.0,
        "americano": 250.0,
        "latte": 300.0,
        "cappuccino": 320.0
    }
    SIZES = {
        "small": 1.0,
        "medium": 1.2,
        "large": 1.4
    }
    MILK_PRICES = {
        "none": 0.0,
        "whole": 30.0,
        "skim": 30.0,
        "oat": 60.0,
        "soy": 50.0
    }
    SYRUP_PRICE = 40.0
    ICED_ADD_ON = 0.2

    SUGAR_LIMIT = 5
    SYRUPS_LIMIT = 4

    def __init__(self,
                 base: str,
                 size: str,
                 milk: str = "none",
                 syrups: tuple[str, ...] = (),
                 sugar: int = 0,
                 iced: bool = False
                 ) -> None:

        self.base: str = base
        self.size: str = size
        self.milk: str = milk
        self.syrups: tuple[str,] = syrups
        self.sugar: int = sugar
        self.iced: bool = iced
        self.price = self.calculate_order()
        self.description = self.generate_description_order()

    def calculate_order(self):
        base_price = self.BASES[self.base] * self.SIZES[self.size]
        extra_cost = self.MILK_PRICES[self.milk] + (len(self.syrups) * self.SYRUP_PRICE)

        total = base_price + extra_cost
        if self.iced:
            total *= (1 + self.ICED_ADD_ON)
        return total

    def generate_description_order(self) -> str:
        order = [self.size, self.base]

        if self.milk != "none":
            order.append(f"with {self.milk} milk")

        if self.syrups:
            order.append("+" + ", ".join(self.syrups))

        if self.iced:
            order.append("(iced)")

        if self.sugar > 0:
            order.append(f"{self.sugar} tsp sugar")

        return " ".join(order)

    def __str__(self) -> str:
        return self.description

my_coffee_order = CoffeeOrder(
    base="latte",
    size="medium",
    milk="oat",
    syrups=("vanilla", "caramel"),
    sugar=2,
    iced=True
)


def test_order():
    assert isinstance(my_coffee_order.base, str)
    assert isinstance(my_coffee_order.price, float)
    assert my_coffee_order.price > 0
    assert "vanilla" in my_coffee_order.syrups

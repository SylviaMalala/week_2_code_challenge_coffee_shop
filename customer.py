from order import Order


class Customer:
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise ValueError("Customer name must be a string.")
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be between 1 and 15 characters.")
        self._name = value

    def orders(self):
        return [order for order in Order.all_orders() if order.customer == self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    def create_order(self, coffee, price):
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        from collections import defaultdict

        spending = defaultdict(float)
        for order in Order.all_orders():
            if order.coffee == coffee:
                spending[order.customer] += order.price

        if not spending:
            return None

        top_customer = max(spending, key=spending.get)
        return top_customer

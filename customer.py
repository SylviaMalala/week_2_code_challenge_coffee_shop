from order import Order

class Customer:
    def __init__(self, name: str):
        self.name = name  # validated via property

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
        # Return all orders placed by this customer
        return [order for order in Order.all_orders() if order.customer == self]

    def coffees(self):
        # Return unique Coffee instances ordered by this customer
        return list({order.coffee for order in self.orders()})

    def create_order(self, coffee, price):
        # Creates an order for this customer
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        # Return customer who spent the most on the given coffee
        # if none, return None
        from collections import defaultdict

        spending = defaultdict(float)
        for order in Order.all_orders():
            if order.coffee == coffee:
                spending[order.customer] += order.price

        if not spending:
            return None

        # max by spending amount
        top_customer = max(spending, key=spending.get)
        return top_customer

class Order:
    _all_orders = []  # class-level list to keep track of all orders

    def __init__(self, customer, coffee, price: float):
        self.customer = customer
        self.coffee = coffee
        self.price = price

        Order._all_orders.append(self)

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Price must be a number.")
        if value < 1.0 or value > 10.0:
            raise ValueError("Price must be between 1.0 and 10.0.")
        self._price = value

    @property
    def customer(self):
        return self._customer

    @customer.setter
    def customer(self, value):
        from customer import Customer
        if not isinstance(value, Customer):
            raise ValueError("customer must be a Customer instance.")
        self._customer = value

    @property
    def coffee(self):
        return self._coffee

    @coffee.setter
    def coffee(self, value):
        from coffee import Coffee
        if not isinstance(value, Coffee):
            raise ValueError("coffee must be a Coffee instance.")
        self._coffee = value

    @classmethod
    def all_orders(cls):
        return cls._all_orders

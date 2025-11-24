import pytest
import sys
import os
# Ensure project root is on sys.path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from customer import Customer
from coffee import Coffee
from order import Order


def setup_function():
    Order._all_orders.clear()


def test_order_appends_to_all_orders():
    c = Customer("Alice")
    cf = Coffee("Latte")
    o = Order(c, cf, 3.5)
    assert o in Order.all_orders()
    assert Order.all_orders()[-1] is o


def test_price_validation_type_and_range():
    c = Customer("Bob")
    cf = Coffee("Mocha")
    with pytest.raises(ValueError):
        Order(c, cf, "free")
    with pytest.raises(ValueError):
        Order(c, cf, 0.5)
    with pytest.raises(ValueError):
        Order(c, cf, 20)

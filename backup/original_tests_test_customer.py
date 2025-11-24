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


def test_name_validation():
    with pytest.raises(ValueError):
        Customer(123)
    with pytest.raises(ValueError):
        Customer("")
    with pytest.raises(ValueError):
        Customer("x" * 16)
    c = Customer("Sam")
    assert c.name == "Sam"


def test_orders_coffees_and_create_order():
    c = Customer("Dana")
    cf1 = Coffee("Americano")
    cf2 = Coffee("Espresso")
    order1 = c.create_order(cf1, 2.5)
    order2 = Order(c, cf2, 3.0)
    assert order1 in c.orders()
    assert order2 in c.orders()
    coffees = c.coffees()
    assert set(coffees) == {cf1, cf2}


def test_most_aficionado():
    c1 = Customer("A")
    c2 = Customer("B")
    cf = Coffee("Cortado")
    Order._all_orders.clear()
    Order(c1, cf, 2.0)
    Order(c1, cf, 3.0)
    Order(c2, cf, 6.0)
    assert Customer.most_aficionado(cf) is c2

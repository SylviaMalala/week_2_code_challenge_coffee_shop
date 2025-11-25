import pytest
import sys
import os
# Ensure project root is on sys.path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from coffee import Coffee
from customer import Customer
from order import Order


def setup_function():
    Order._all_orders.clear()


def test_name_validation():
    with pytest.raises(ValueError):
        Coffee(123)
    with pytest.raises(ValueError):
        Coffee("ab")
    c = Coffee("Flat White")
    assert c.name == "Flat White"


def test_orders_customers_num_and_average_price():
    c1 = Customer("U")
    c2 = Customer("V")
    cf = Coffee("Macchiato")
    Order._all_orders.clear()
    Order(c1, cf, 2.0)
    Order(c2, cf, 4.0)
    ords = cf.orders()
    assert len(ords) == 2
    customers = cf.customers()
    assert set(customers) == {c1, c2}
    assert cf.num_orders() == 2
    assert cf.average_price() == pytest.approx(3.0)
    new_cf = Coffee("Turkish")
    assert new_cf.average_price() == 0

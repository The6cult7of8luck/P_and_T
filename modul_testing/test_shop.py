from shop import subtotal, discount, delivery
import pytest

# ТЕСТИРУЕМ subtotal([]):
def test_subtotal1():
    assert subtotal([]) == 0

def test_subtotal2():
    assert subtotal([10]) == 10

def test_subtotal3():
    assert subtotal([5, 5]) == 10

def test_subtotal4():
    assert subtotal([0]) == 0

def test_subtotal5():
    with pytest.raises(ValueError):
        subtotal([-500])

def test_subtotal6():
    with pytest.raises(ValueError):
        subtotal([0, 1, 3, 4, -5])

# ТЕСТИРУЕМ discount(total, percent):
def test_discount1():
    assert discount(500, 0) == 0

def test_discount2():
    assert discount(500, 100) == 500
    
def test_discount3():
    assert discount(500, 50) == 250
    
def test_discount4():
    assert discount(105, 10) == 10
    
def test_discount5():
    with pytest.raises(ValueError):
        discount(500, -10)
    
def test_discount6():    
    with pytest.raises(ValueError):
        discount(500, 125)

def test_discount7():    
    with pytest.raises(ValueError):
        discount(-500, 50)

# ТЕСТИРУЕМ delivery(total, express=False):

def test_delivery1():
    assert delivery(2999, 0) == 200

    
def test_delivery2():
    assert delivery(3000, 0) == 0

    
def test_delivery3():
    assert delivery(3001, 0) == 0

    
def test_delivery4():
    assert delivery(500, 1) == 500

    
def test_delivery5():
    assert delivery(5000, 1) == 500

    
def test_delivery6():
    with pytest.raises(ValueError):
        delivery(-500, 1)

def test_delivery7():    
    with pytest.raises(ValueError):
        delivery(-500, 0)
from shop import subtotal, discount, delivery, calculate_order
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

""" def test_delivery1():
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
        delivery(-500, 0) """

@pytest.mark.parametrize("total,express,expected", [
    (2999, False, 200),
    (3000, False, 0),
    (3001, False, 0),
    (500, True, 500),
    (5000, True, 500),
])
def test_delivery_cases(total, express, expected):
    assert delivery(total, express) == expected



@pytest.fixture
def small_cart():
    return [1000, 500]  

@pytest.fixture
def large_cart():
    return [2000, 1200] 

def test_subtotal7(small_cart):
    assert subtotal(small_cart) == 1500

def test_subtotal8(large_cart):
    assert subtotal(large_cart) == 3200

def test_calculate_order1(small_cart):
    res = calculate_order(small_cart)
    assert res == {"items_total": 1500, "discount": 0, "shipping": 200, "to_pay": 1700}

def test_calculate_order2(large_cart):
    res = calculate_order(large_cart)
    assert res == {"items_total": 3200, "discount": 0, "shipping": 0, "to_pay": 3200}

def test_calculate_order3(small_cart):
    res = calculate_order(small_cart, percent=10)
    assert res == {"items_total": 1500, "discount": 150, "shipping": 200, "to_pay": 1550}

def test_calculate_order4(large_cart):
    res = calculate_order(large_cart, percent=10)
    assert res == {"items_total": 3200, "discount": 320, "shipping": 200, "to_pay": 3080}

def test_calculate_order5(large_cart):
    res = calculate_order(large_cart, percent=10, express=True)
    assert res == {"items_total": 3200, "discount": 320, "shipping": 500, "to_pay": 3380}

@pytest.mark.parametrize("prices,percent", [
    ([], 0),          
    ([100, -50], 0),  
    ([100], -1),      
    ([100], 101),    
])
def test_calculate_order(prices, percent):
    with pytest.raises(ValueError):
        calculate_order(prices, percent)

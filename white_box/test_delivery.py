from delivery import calculate_delivery_cost



def test_tc1_negative_distance():
    assert calculate_delivery_cost(-5, 2, False) == -1


def test_tc2_zero_weight():
    assert calculate_delivery_cost(5, 0, False) == -1


def test_tc3_short_distance_base():
    assert calculate_delivery_cost(5, 2, False) == 200


def test_tc4_medium_distance():
    assert calculate_delivery_cost(20, 2, False) == 350


def test_tc5_long_distance():
    assert calculate_delivery_cost(60, 2, False) == 900


def test_tc6_heavy_weight_surcharge():
    assert calculate_delivery_cost(5, 10, False) == 450


def test_tc7_express_surcharge():
    assert calculate_delivery_cost(5, 2, True) == 300


def test_tc8_max_cost_cap():
    assert calculate_delivery_cost(100, 60, True) == 5000

def test_bv_zero_distance_valid():
    assert calculate_delivery_cost(0, 1, False) == 200


def test_bv_upper_border_10km_5kg():
    assert calculate_delivery_cost(10, 5, False) == 200


def test_bv_upper_border_50km():
    assert calculate_delivery_cost(50, 5, False) == 800
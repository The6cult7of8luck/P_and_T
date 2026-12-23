from unittest.mock import Mock
import pytest
from checkout import place_order


@pytest.mark.parametrize(
    "basket,disc,fast,tx_code,expected_receipt",
    (
        (
            [1000, 500],
            0,
            False,
            "TX-101",
            {"items_total": 1500, "discount": 0, "shipping": 200, "to_pay": 1700, "payment_id": "TX-101"},
        ),
        (
            [2000, 1200],
            0,
            False,
            "TX-102",
            {"items_total": 3200, "discount": 0, "shipping": 0, "to_pay": 3200, "payment_id": "TX-102"},
        ),
        (
            [2000, 1200],
            10,
            True,
            "TX-103",
            {"items_total": 3200, "discount": 320, "shipping": 500, "to_pay": 3380, "payment_id": "TX-103"},
        ),
    ),
)
def test_place_order1(basket, disc, fast, tx_code, expected_receipt):
    pay_api = Mock()
    sms_api = Mock()
    pay_api.charge.return_value = tx_code

    actual = place_order(basket, disc, fast, pay_api, sms_api)

    pay_api.charge.assert_called_once_with(expected_receipt["to_pay"])
    sms_api.send.assert_called_once_with(f"Заказ оплачен: {tx_code}")
    assert actual == expected_receipt


def test_place_order2():
    pay_api = Mock()
    sms_api = Mock()
    pay_api.charge.side_effect = RuntimeError("Ошибка банка")

    with pytest.raises(RuntimeError):
        place_order([1000, 500], 0, False, pay_api, sms_api)

    pay_api.charge.assert_called_once_with(1700)
    sms_api.send.assert_not_called()


@pytest.mark.parametrize(
    "bad_basket,bad_disc",
    [
        ([], 0),
        ([100, -50], 0),
        ([500], 150),
    ],
)
def test_place_order3(bad_basket, bad_disc):
    pay_api = Mock()
    sms_api = Mock()

    with pytest.raises(ValueError):
        place_order(bad_basket, bad_disc, False, pay_api, sms_api)

    pay_api.charge.assert_not_called()
    sms_api.send.assert_not_called()

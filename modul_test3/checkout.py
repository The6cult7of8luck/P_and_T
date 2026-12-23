from shop import calculate_order


def place_order(prices, percent, express, payment_gateway, notifier):
    receipt = calculate_order(prices, percent, express)
    tx_id = payment_gateway.charge(receipt["to_pay"])
    notifier.send(f"Заказ оплачен: {tx_id}")
    return {**receipt, "payment_id": tx_id}

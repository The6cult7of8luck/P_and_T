def subtotal(prices):
    if len(prices) == 0:
        return 0
    for i in prices:
        if i < 0:
            raise ValueError("Отрицательная цена")
    return sum(prices[:])


def discount(total, percent):
    if total < 0:
        raise ValueError("Отрицательная сумма")
    if percent < 0 or percent > 100:
        raise ValueError("Недопустимый процент")
    return total * percent // 100


def delivery(total, express=False):
    if total < 0:
        raise ValueError("Недопустимая цена")
    if express:
        return 500
    elif total >= 3000:
        return 0
    return 200

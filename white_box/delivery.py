def calculate_delivery_cost(distance_km: float, weight_kg: float, is_express: bool) -> float:
    """
    Расчёт стоимости доставки:
    - Некорректные входные данные -> -1
    - Базовый тариф: 200 руб. (до 10 км включительно)
    - 10..50 км: +15 руб./км за каждый км сверх 10
    - Свыше 50 км: +10 руб./км за каждый км сверх 50
    - Вес свыше 5 кг: +50 руб./кг за каждый кг сверх 5
    - Экспресс-доставка: x1.5
    - Максимальная стоимость: 5000 руб.
    """
    if distance_km < 0:
        return -1
    if weight_kg <= 0:
        return -1

    if distance_km <= 10:
        cost = 200
    elif distance_km <= 50:
        cost = 200 + (distance_km - 10) * 15
    else:
        cost = 200 + 40 * 15 + (distance_km - 50) * 10

    if weight_kg > 5:
        cost += (weight_kg - 5) * 50

    if is_express:
        cost *= 1.5

    if cost > 5000:
        cost = 5000

    return cost
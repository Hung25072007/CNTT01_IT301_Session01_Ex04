def top_prices(prices, k):
    return sorted(prices, reverse=True)[:k]


def average_price(prices):
    if not prices:
        return None

    total = 0
    for p in prices:
        total += p

    return total / len(prices)


def cheapest_after_discount(prices, percent):
    return min(p * (100 - percent) // 100 for p in prices)

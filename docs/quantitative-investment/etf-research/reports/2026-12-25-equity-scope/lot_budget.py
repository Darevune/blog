"""Fee-inclusive sizing for hypothetical ETF fills, not a fill model."""
from decimal import Decimal as D


def size(budget, price, rate=D('.0003'), minimum=D(5), lot=100):
    if not all(x.is_finite() for x in (budget,price,rate,minimum)) or budget < 0 or price <= 0 or rate < 0 or minimum < 0 or type(lot) is not int or lot <= 0:
        raise ValueError('Invalid sizing inputs')
    lot_cost = price * lot
    lots = max(0, min(int((budget-minimum)//lot_cost), int(budget//(lot_cost*(1+rate)))))
    notional = lots*lot_cost
    fee = max(minimum, notional*rate) if lots else D(0)
    return lots*lot, fee, budget-notional-fee


if __name__ == '__main__':
    assert size(D(105),D(1)) == (100,D(5),D(0))
    assert size(D('104.99'),D(1)) == (0,D(0),D('104.99'))
    assert size(D(200000),D(100)) == (1900,D(57),D(9943))
    for price in map(D, ('2.630','2.862','100')):
        print(price, *size(D(200000),price))

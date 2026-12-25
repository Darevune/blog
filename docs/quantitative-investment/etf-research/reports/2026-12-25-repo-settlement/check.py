"""Settlement and interest only; no historical quote or execution inference."""
from bisect import bisect_left, bisect_right
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP


def dates(sessions, trade, term):
    if term not in (1, 7) or tuple(sorted(set(sessions))) != tuple(sessions):
        raise ValueError('Expected an ordered unique calendar and GC001 or GC007')
    if trade not in sessions:
        raise ValueError('Not a trading session')
    first = bisect_right(sessions, trade)
    maturity = bisect_left(sessions, trade + timedelta(days=term))
    if maturity + 1 >= len(sessions):
        raise ValueError('Calendar does not cover maturity settlement')
    return sessions[first], sessions[maturity], sessions[maturity+1]


def gross(principal, annual_rate, first, settlement):
    if principal <= 0 or settlement <= first:
        raise ValueError('Invalid principal or interval')
    return (principal * annual_rate * (settlement-first).days / 365).quantize(Decimal('.01'), rounding=ROUND_HALF_UP)


if __name__ == '__main__':
    days = tuple(date(2017,5,n) for n in (25,26,31)) + (date(2017,6,1),date(2017,6,2),date(2017,6,5))
    start, maturity, final = dates(days, days[0], 1)
    if (start,maturity,final)!=(days[1],days[1],days[2]) or gross(Decimal(200000),Decimal('.03'),start,final)!=Decimal('82.19'):
        raise AssertionError('SSE holiday example differs')
    if dates(days,days[1],7)!=(days[2],days[4],days[5]):
        raise AssertionError('Seven-day maturity differs')
    try:
        dates(days,days[-1],1)
    except ValueError:
        print('Holiday, 7-day and incomplete-calendar cases passed')
    else:
        raise AssertionError('Accepted incomplete calendar')

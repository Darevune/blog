"""Conservative cash gate for a single simulated repo-to-ETF handoff."""
from datetime import datetime, timedelta, timezone

SHANGHAI = timezone(timedelta(hours=8))


def can_reuse(order_at, cash_available_at, maturity_day):
    if order_at.utcoffset() is None:
        raise ValueError('Order requires a timezone')
    if cash_available_at is None:
        return False
    if cash_available_at.utcoffset() is None:
        raise ValueError('Cash evidence requires a timezone')
    if cash_available_at.astimezone(SHANGHAI).date() < maturity_day:
        raise ValueError('Cash evidence predates maturity')
    return cash_available_at.astimezone(timezone.utc) < order_at.astimezone(timezone.utc)


if __name__ == '__main__':
    from datetime import date
    maturity = date(2026,12,25)
    opening = datetime.fromisoformat('2026-12-25T09:30:00+08:00')
    cases = [(None, False), ('09:29:59', True), ('09:30:00', False), ('09:31:00', False)]
    for stamp, expected in cases:
        observed = datetime.fromisoformat(f'{maturity}T{stamp}+08:00') if stamp else None
        if can_reuse(opening, observed, maturity) != expected:
            raise AssertionError(stamp)
    if not can_reuse(opening, datetime.fromisoformat('2026-12-24T16:00:00Z'), maturity):
        raise AssertionError('Shanghai maturity date across UTC midnight')
    for invalid in ('2026-12-24T23:59:59+08:00', '2026-12-25T09:00:00'):
        try:
            can_reuse(opening, datetime.fromisoformat(invalid), maturity)
        except ValueError:
            continue
        raise AssertionError(invalid)
    print('Seven availability cases passed')

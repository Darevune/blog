"""Point-in-time percentile for a single, externally verified PE series."""
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal

SHANGHAI = timezone(timedelta(hours=8))


@dataclass(frozen=True)
class Observation:
    session: date
    published: datetime
    pe: Decimal


def percentile(rows, sessions, cutoff):
    """Return midrank or None; sessions includes target and a fixed prior window."""
    sessions = tuple(sessions)
    if len(sessions)<2 or tuple(sorted(set(sessions)))!=sessions or cutoff.utcoffset() is None:
        raise ValueError('Need ordered sessions and timezone-aware cutoff')
    visible = {}
    versions = {}
    for row in rows:
        if row.session not in sessions:
            continue
        if row.published.utcoffset() is None:
            raise ValueError('Publication time must include timezone')
        if row.published >= cutoff:
            continue
        if row.published < datetime.combine(row.session, time(15), SHANGHAI):
            raise ValueError('Closing PE cannot be published before session close')
        key = (row.session, row.published)
        if key in versions and versions[key].as_tuple() != row.pe.as_tuple():
            prior = versions[key]
            if not (prior.is_finite() and row.pe.is_finite() and prior == row.pe):
                raise ValueError('Conflicting PE at the same publication time')
        versions[key] = row.pe
        old = visible.get(row.session)
        if not old or row.published > old.published:
            visible[row.session] = row
    if any(t not in visible or not visible[t].pe.is_finite() or visible[t].pe<=0 for t in sessions):
        return None
    current = visible[sessions[-1]].pe
    past = [visible[t].pe for t in sessions[:-1]]
    return (sum(v<current for v in past)+Decimal('.5')*sum(v==current for v in past))/len(past)

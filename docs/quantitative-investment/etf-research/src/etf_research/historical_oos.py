"""Calendar-only split for the pre-registered historical ETF comparison."""
from dataclasses import dataclass

from .observation_experiment import HORIZON, Window, windows


@dataclass(frozen=True)
class HistoricalFold:
    year: int
    training: tuple[Window, ...]
    testing: tuple[Window, ...]
    unused_tail: tuple


def historical_folds(sessions, years=range(2021, 2027)):
    """Plan windows before looking at prices, evidence, or model outputs.

    Training windows may overlap one another, but their last session must
    precede the test segment. Test windows never overlap or cross years.
    A training candidate must still pass the caller's label readiness gate.
    """
    sessions = tuple(sessions)
    candidates = tuple(windows(sessions))
    folds = []
    for year in years:
        indices = [i for i, day in enumerate(sessions) if day.year == year]
        if not indices:
            continue
        start, stop = indices[0], indices[-1]+1
        if start == 0:
            raise ValueError('Test year has no prior calendar anchor')
        remainder = (stop-start) % HORIZON
        end = stop-remainder
        testing = tuple(Window(sessions[i-1], sessions[i:i+HORIZON])
                        for i in range(start, end, HORIZON))
        training = tuple(w for w in candidates if w.last < sessions[start])
        folds.append(HistoricalFold(year, training, testing, sessions[end:stop]))
    return tuple(folds)

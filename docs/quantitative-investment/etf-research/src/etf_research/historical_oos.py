"""Calendar and input gates for the pre-registered historical ETF comparison."""
from dataclasses import dataclass
from datetime import datetime, time, timedelta
from decimal import Decimal

from .observation_experiment import (
    HORIZON, MIN_TRAIN, SCENARIOS, SYMBOLS, Window, five_day_label, label_vector,
    ridge_fit, ridge_predict, sleeve_inputs, total_return_levels, windows,
)
from .policy_events import TZ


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


def historical_features(data, window):
    """Six close-based inputs; reconstructed history is not a live receipt.

    Date-only notices from the execution date cannot prove 08:55 awareness.
    Refuse a window with a known but not yet admissible in-window distribution
    rather than silently treating it as zero.
    """
    anchor = data.sessions.index(window.anchor)
    days = data.sessions[max(anchor-20, 0):anchor+1]
    if len(days) != 21:
        return None
    features = []
    for symbol in SYMBOLS:
        bars = [data.bars.get(symbol, {}).get(day) for day in days]
        if any(bar is None or bar.day != day or bar.price_mode != 'unadjusted'
               for day, bar in zip(days, bars, strict=True)):
            return None
        amounts = dict.fromkeys(days[1:], Decimal(0))
        for event in data.dividends:
            if event.symbol == symbol and event.ex_date in amounts:
                if event.announcement_date >= window.entry:
                    return None
                amounts[event.ex_date] += event.per_share
        features.extend(sleeve_inputs(total_return_levels([bar.close for bar in bars],
                                                           list(amounts.values()))))
    return tuple(features)


def training_label_visible(window, ready_at, test_start):
    """Require a completed window and strictly pre-fold evidence availability."""
    if ready_at is None:
        return False
    if ready_at.utcoffset() is None:
        raise ValueError('Label readiness must carry a time zone')
    floor = datetime.combine(window.last, time(16), TZ)
    boundary = datetime.combine(test_start, time.min, TZ)
    return floor <= ready_at < boundary


def historical_execution(data, window, *, weight, scenario):
    """Daily-bar execution sensitivity, not independently confirmed opening fills.

    In the absence of archived opening status, a verified opening print is
    the scenario input. A date-only ex-date notice on entry is ambiguous;
    exclude that entire paired window rather than assume tradability.
    """
    opening = dict.fromkeys(SYMBOLS, 'tradable')
    for event in data.dividends:
        if event.symbol in opening and event.ex_date == window.entry:
            if event.announcement_date >= window.entry:
                return None
            opening[event.symbol] = 'known_ex_dividend_day'
    return five_day_label(data, window, opening, weight=weight, scenario=scenario)


def reconstructed_label_ready_at(data, window):
    """Retrospective availability proxy, never an observed archive timestamp."""
    ready = datetime.combine(window.last, time(16), TZ)
    for event in data.dividends:
        if window.entry <= event.record_date <= window.last:
            # A notice provides only its publication date, not intraday availability.
            ready = max(ready, datetime.combine(event.announcement_date+timedelta(days=1), time.min, TZ))
    return ready


def historical_comparison(data):
    """Fit once per year on mid-cost 50/50 labels, then vary execution costs only."""
    half, zero = Decimal('.5'), Decimal(0)
    features = {}
    training_labels = {}
    output = []
    for fold in historical_folds(data.sessions):
        if not fold.testing:
            continue
        test_start = fold.testing[0].entry
        x, y = [], []
        for window in fold.training:
            if not training_label_visible(window, reconstructed_label_ready_at(data, window), test_start):
                continue
            if window not in features:
                features[window] = historical_features(data, window)
            if features[window] is None:
                continue
            if window not in training_labels:
                training_labels[window] = historical_execution(data, window, weight=half, scenario='base')
            label = training_labels[window]
            if label is not None:
                x.append(features[window])
                y.append(label_vector(label))
        model = ridge_fit(x, y) if len(x) >= MIN_TRAIN else None
        rows = []
        for window in fold.testing:
            row = dict(entry=window.entry.isoformat(), last=window.last.isoformat())
            rows.append(row)
            vector = historical_features(data, window)
            if vector is None or model is None:
                row['excluded'] = 'missing_features' if vector is None else 'insufficient_training'
                continue
            predicted = float(ridge_predict(model, [vector])[0, 0])
            risk_on = predicted > 0
            cases = {}
            for scenario in SCENARIOS:
                mixed = historical_execution(data, window, weight=half, scenario=scenario)
                bond = historical_execution(data, window, weight=zero, scenario=scenario)
                if mixed is not None and bond is not None:
                    cases[scenario] = dict(mixed=mixed, bond=bond, signal=mixed if risk_on else bond)
            if len(cases) != len(SCENARIOS):
                row['excluded'] = 'missing_execution_evidence'
                continue
            row.update(predicted=predicted, riskOn=risk_on, scenarios=cases)
        output.append(dict(year=fold.year, trainingRows=len(x), candidates=len(rows), rows=rows))
    return output

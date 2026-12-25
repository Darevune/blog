"""Reconcile nightly month previews with dated archive and decision evidence."""
from datetime import time

from audit_observation_assessment_progress import completed_timer_output
from observation_monthly import SOURCES
from seal_observation_monthly import TIMER
from etf_research.policy_events import instant


SERVICE = 'etf-research-monthly-coverage.service'


def completed_monthly_check(day, journal, clock):
    timing, output = completed_timer_output(day, time(21,5), TIMER, SERVICE, journal, clock)
    observed = instant(output['observedAt'])
    if not instant(timing['activatedAt']) <= observed <= min(
            instant(timing['latestStartAt']), instant(timing['loggedAt'])):
        raise ValueError('Monthly report used a cutoff outside its original timer execution')
    return dict(timing, output=output)


def dated_coverage_changes(before, after, observed):
    """Show backfills and new gaps even when aggregate counts change by the same amount."""
    old = {row['day']:row for row in before['days']}
    rows = {row['day']:row for row in after['days']}
    if len(old) != len(before['days']) or len(rows) != len(after['days']):
        raise ValueError('Duplicate exchange session in month coverage')
    if not old.keys() <= rows.keys():
        raise ValueError('An earlier exchange session is missing from the later month view')
    changes = []
    for day,row in rows.items():
        prior = old.get(day)
        current = row['sources']
        source_delta = {}
        for source in SOURCES:
            previous = prior['sources'][source] if prior is not None else None
            if current[source] != previous:
                source_delta[source] = dict(before=previous, after=current[source])
        if prior is None or source_delta or prior['qualified'] != row['qualified']:
            changes.append(dict(day=day, newSession=prior is None, previousQualified=prior['qualified'] if prior else None,
                                qualified=row['qualified'], cutoffAt=row['cutoffAt'], sources=source_delta))
    gaps = []
    for day,row in rows.items():
        if row['qualified']:
            continue
        cutoff = row['cutoffAt']
        state = ('cutoff_unknown' if cutoff is None else
                 'awaiting_cutoff' if observed < instant(cutoff) else 'cutoff_elapsed')
        gaps.append(dict(day=day, state=state, cutoffAt=cutoff,
                         missingSources=[key for key in SOURCES if row['sources'][key]['status']=='missing']))
    return dict(changes=changes, gaps=gaps)

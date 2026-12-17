"""Manually retain the current calendar observation, independently of release gates."""
import argparse
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-12-next-worst-workbench'))
import previous_archive_gate as gate


def retain(day, store, verify=False):
    due = gate.SCHEDULED.replace(year=day.year,month=day.month,day=day.day)
    path = store/(day.isoformat()+'.json')
    if verify:
        ticket = json.loads(path.read_bytes())
    else:
        ticket = gate.observe_trigger(due)
        store.mkdir(mode=0o700,parents=True,exist_ok=True)
        with path.open('x',encoding='utf8') as f:
            json.dump(ticket,f,sort_keys=True)
            f.flush()
            os.fsync(f.fileno())
        gate.require(json.loads(path.read_bytes())==ticket,'Observation readback differs')
    # A pending or failed service must not erase the original observation.
    _,finished,receipt = gate.service_evidence(due,ticket)
    mirror = receipt['mirror']
    gate.require(mirror['status']=='verified' and mirror['snapshot']==receipt['snapshot'],'Mirror receipt mismatch')
    return dict(day=str(day),ticketSha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                finished=finished.isoformat(),snapshot=receipt['snapshot'],files=receipt['files'])


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('day',type=date.fromisoformat)
    parser.add_argument('store',type=Path)
    parser.add_argument('--verify',action='store_true')
    print(json.dumps(retain(**vars(parser.parse_args())),indent=2))

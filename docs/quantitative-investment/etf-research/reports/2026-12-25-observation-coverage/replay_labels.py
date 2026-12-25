"""Read-only five-window rehearsal; run on Ubuntu with the project Python."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from etf_research.evidence_archive import capture, restore


PROBE = '''
import atexit, hashlib, json, os, sys
from datetime import date
from pathlib import Path
price, obs, archive = roots = tuple(map(Path, sys.argv[1:4]))
sys.path[:0] = [str(price/'src'), str(obs/'scripts')]
if sys.argv[4]:
    paths = set()
    def audit(event, args):
        if event == 'open' and isinstance(args[0], (str, bytes)):
            f = Path(os.fsdecode(args[0])).absolute()
            if any(f.is_relative_to(r) for r in roots):
                paths.add(str(f))
    sys.addaudithook(audit)
    @atexit.register
    def save():
        Path(sys.argv[4]).write_text(json.dumps(sorted(paths)))
from observation_labels import assemble_label
from etf_research import admission
from etf_research.policy_events import instant
from etf_research.publication import read, encoded
assert Path(admission.__file__).is_relative_to(price)
assert Path(assemble_label.__code__.co_filename).is_relative_to(obs)
for d in (11, 14, 15, 16, 17):
    entry = date(2026, 12, d)
    old = read(obs/'reports/research-labels'/str(entry)/'1a6dfaf1a1324f2197bf1ac7080b35f3/records/label.json')['payload']
    x = assemble_label(price, obs, archive, entry, instant(old['observedAt']),
                       decision_folder=obs/old['decision']['path'], allow_catchup=True)
    if sys.argv[5:] == ['expect-changed-distribution']:
        assert x['status'] == 'evidence_missing' and x['labels'] is None
        assert x['gaps']['2026-12-17'] == {
            'reason': 'price_evidence_invalid', 'error': 'Reviewed distribution evidence changed'}
        print('Altered distribution response rejected in the isolated replay')
        break
    assert x['status'] == 'evidence_complete' and x['labels'] and not x['gaps']
    assert (x['decision'], x['sessions']) == (old['decision'], old['sessions'])
    print(entry, hashlib.sha256(encoded(x)).hexdigest())
'''


def main():
    roots = tuple(Path(x).resolve(strict=True) for x in sys.argv[1:])
    if len(roots) != 3 or len(set(roots)) != 3:
        raise SystemExit('Provide main project, observation project, and observation archive')
    venv = Path(sys.executable).parent.parent
    runtime = Path(os.readlink(sys.executable)).parent.parent
    mounts = ('/usr', '/lib', '/lib64', str(venv), str(runtime))
    with TemporaryDirectory(dir='/tmp', prefix='etf-label-replay-') as folder:
        work = Path(folder)
        probe = work/'probe.py'
        probe.write_text(PROBE)
        log = work/'reads.json'
        command = ['bwrap', '--unshare-net', '--clearenv', '--chdir', '/']
        for path in mounts:
            command += ['--ro-bind', path, path]
        for path in roots:
            command += ['--ro-bind', str(path), str(path)]
        python = [sys.executable, '-I', '-B', '-X', 'pycache_prefix=/unused-cache', '/replay/probe.py']
        baseline = subprocess.check_output(command + ['--bind', folder, '/replay', '--']
                                           + python + [*map(str, roots), '/replay/reads.json'])
        files = {}
        for name in json.loads(log.read_text()):
            source = Path(name)
            if not source.is_file():
                continue
            idx = next(i for i, root in enumerate(roots) if source.is_relative_to(root))
            assert source.resolve() == source
            files[Path(str(idx))/source.relative_to(roots[idx])] = source
        size = sum(p.stat().st_size for p in files.values())
        assert size < 350_000_000 and shutil.disk_usage(work).free > size*4
        stage = work/'stage'
        for relative, source in files.items():
            target = stage/relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
        restored = work/'restored'
        sealed = capture(stage, work/'archive', list(map(str, files)))
        restore(work/'archive', sealed['snapshot'], restored)
        shutil.copyfile(probe, restored/'probe.py')
        isolated = ['bwrap', '--unshare-net', '--clearenv', '--chdir', '/']
        for path in mounts:
            isolated += ['--ro-bind', path, path]
        mounted = isolated + ['--ro-bind', str(restored), '/replay']
        replay = ['--'] + python + ['/replay/0', '/replay/1', '/replay/2', '']
        result = subprocess.check_output(mounted + replay)
        assert result == baseline
        response = '0/data/snapshots/20261217T125608Z-511010-fhsp/response.body'
        assert (restored/response).stat().st_size > 0
        empty = work/'empty-response'
        empty.touch(exist_ok=False)
        rejected = subprocess.check_output(mounted + ['--ro-bind', str(empty), '/replay/'+response]
                                           + replay + ['expect-changed-distribution'])
        print(len(files), size, sealed['snapshot'])
        print(result.decode(), end='')
        print(rejected.decode(), end='')


if __name__ == '__main__':
    main()

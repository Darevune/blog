"""GitHub read-back proof for the public independent observation catalog."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryFile
from urllib.parse import quote
from urllib.request import urlopen

from readback_clock import check_readback_clock, readback_time
from etf_research.evidence_archive import (
    PUBLIC_OBSERVATION_CATALOG as CATALOG, public_catalog_history, public_catalog_history_path,
    public_catalog_proof_path as proof_path, safe_path,
)
from etf_research.policy_events import instant
from etf_research.publication import create, read, sha

PREFIX = 'docs/quantitative-investment/etf-research/'
GITHUB = 'Darevune/blog'
COMMIT = re.compile(r'[0-9a-f]{40}')
CHECKSUM = re.compile(r'[0-9a-f]{64}')
BRANCH_REF = 'refs/heads/redesign-pc'



def checked_readback(root, catalog, catalog_hash, observed):
    try:
        proof = read(safe_path(root, proof_path(catalog_hash)))
    except FileNotFoundError:
        return dict(status='awaiting_readback')
    except (OSError, ValueError):
        return dict(status='unverified')
    try:
        check_readback_clock(proof)
        head = catalog['batches'][-1]
        receipt_path = safe_path(root, head['receipt'])
        receipt_bytes = receipt_path.read_bytes()
        receipt = json.loads(receipt_bytes)
        pack_manifest = safe_path(root, head['pack']+'/manifest.json')
        if (catalog['schemaVersion'] != 1 or proof['schemaVersion'] != 1
                or not COMMIT.fullmatch(proof['commit']) or proof['catalogSha256'] != catalog_hash
                or proof['batchCount'] != len(catalog['batches'])
                or proof['batchId'] != head['batchId'] or proof['batchId'] != receipt['batchId']
                or proof['batchId'] != catalog['head']['batchId']
                or head['receiptSha256'] != sha256(receipt_bytes).hexdigest()
                or proof['manifestSha256'] != catalog['head']['manifestSha256']
                or proof['manifestSha256'] != receipt['packManifestSha256']
                or proof['manifestSha256'] != sha(pack_manifest)
                or instant(proof['through']) != instant(receipt['asOf'])
                or not instant(proof['through']) <= instant(receipt['sealedAt']) <= instant(proof['verifiedAt'])):
            return dict(status='unverified')
        if instant(proof['verifiedAt']) > observed:
            return dict(status='awaiting_readback')
        result = {key: proof[key] for key in ('through', 'verifiedAt', 'batchCount', 'batchId',
                                             'commit', 'catalogSha256', 'manifestSha256')}
        if 'verificationClock' in proof:
            result['clockSource'] = proof['verificationClock']['source']
        scope = proof.get('readbackScope')
        count = proof.get('filesReadBack')
        inventory = proof.get('inventorySha256')
        if scope == 'complete_evidence_chain':
            if (type(count) is not int or count <= 0
                    or (inventory is not None and not CHECKSUM.fullmatch(inventory))):
                return dict(status='unverified')
            result.update(readbackScope=scope, filesReadBack=count)
            if inventory is not None:
                result['inventorySha256'] = inventory
        elif scope is not None or inventory is not None:
            return dict(status='unverified')
        elif count is not None:
            # Older receipts checked the catalog, pack manifests and indexes, and batch receipts.
            if type(count) is not int or count != 3 + 3 * result['batchCount']:
                return dict(status='unverified')
            result.update(readbackScope='catalog_manifests', filesReadBack=count)
        return dict(status='verified', **result,
                    catalogUrl=f"https://github.com/{GITHUB}/blob/{proof['commit']}/{PREFIX}{CATALOG}")
    except (OSError, ValueError, TypeError, KeyError, IndexError):
        return dict(status='unverified')



def public_evidence(root, observed):
    if root is None:
        return dict(status='unavailable')
    try:
        raw = safe_path(root, CATALOG).read_bytes()
        digest = sha256(raw).hexdigest()
        current = json.loads(raw)
        result = checked_readback(root, current, digest, observed)
        if result['status'] == 'verified':
            return result
        verified = []
        for key, _, previous in public_catalog_history(root, current):
            if key == digest:
                continue
            past = checked_readback(root, previous, key, observed)
            if past['status'] == 'verified':
                verified.append(past)
        return max(verified, key=lambda item: (item['batchCount'], instant(item['verifiedAt'])), default=result)
    except FileNotFoundError:
        return dict(status='awaiting_readback')
    except (OSError, ValueError, TypeError, KeyError, IndexError):
        return dict(status='unverified')


def public_readback_selection(project, observed):
    """Load the exact catalog already verified from GitHub at the requested time."""
    proof = public_evidence(project, observed)
    if proof['status'] != 'verified':
        return proof, None
    expected = proof['catalogSha256']
    raw = safe_path(project,CATALOG).read_bytes()
    if sha256(raw).hexdigest() != expected:
        raw = safe_path(project,public_catalog_history_path(expected)).read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError('Selected public read-back catalog bytes differ')
    catalog = json.loads(raw)
    if (catalog['head']['manifestSha256'] != proof['manifestSha256'] or
            len(catalog['batches']) != proof['batchCount']):
        raise ValueError('Selected public catalog differs from its read-back proof')
    verify_readback_inventory(project,catalog,proof)
    return proof, catalog


def fetch_public_tip(root, remote):
    def git(*arguments):
        return subprocess.check_output(['git', *arguments],cwd=root)

    url = git('remote','get-url','--',remote).decode('utf-8').strip()
    repository = GITHUB.lower()
    if url.lower() not in (f'https://github.com/{repository}.git',f'https://github.com/{repository}',
                           f'git@github.com:{repository}.git',f'ssh://git@github.com/{repository}.git'):
        raise ValueError('Read-back remote must resolve to the configured public GitHub repository')
    git('fetch','--no-tags','--no-recurse-submodules','--',remote,BRANCH_REF)
    return git('rev-parse','--verify','FETCH_HEAD').decode('ascii').strip()


def require_public_ancestor(root, commit, branch_tip):
    contains = subprocess.run(['git','merge-base','--is-ancestor',commit,branch_tip],cwd=root,check=False)
    if contains.returncode:
        raise ValueError('Requested commit is not in the fetched GitHub publication branch')


def verify_fetched_objects(root, commit, paths, remote, *, expected_hashes=None):
    """Read exact blobs from a commit reached through the public GitHub branch."""
    branch_tip = fetch_public_tip(root,remote)
    require_public_ancestor(root,commit,branch_tip)
    compare_git_blobs(root,commit,paths,expected_hashes)
    return dict(readbackTransport='git',readbackBranchTip=branch_tip)


def compare_git_blobs(root, commit, paths, expected_hashes):
    for name, digest in git_blob_hashes(root,commit,paths).items():
        expected = sha(safe_path(root,name)) if expected_hashes is None else expected_hashes[name]
        if digest != expected:
            raise ValueError('GitHub read-back differs: '+name)


def git_blob_hashes(root, commit, paths):
    """Hash one pinned Git tree's blobs, preserving absent paths as unknown."""
    def compare(stream, name):
        line = stream.readline()
        if line.endswith(b' missing\n'):
            return None
        header = line.split()
        if len(header)!=3 or header[1]!=b'blob' or not header[2].isdigit():
            raise ValueError('GitHub read-back differs: '+name)
        remaining = int(header[2])
        digest = sha256()
        while remaining:
            block = stream.read(min(remaining,256*1024))
            if not block:
                raise ValueError('GitHub read-back ended early: '+name)
            digest.update(block)
            remaining -= len(block)
        if stream.read(1)!=b'\n':
            raise ValueError('GitHub read-back differs: '+name)
        return digest.hexdigest()

    paths = tuple(paths)
    with TemporaryFile() as requests:
        for name in paths:
            if '\n' in name or '\r' in name:
                raise ValueError('Invalid Git evidence path')
            requests.write(f'{commit}:{PREFIX}{name}\n'.encode('utf-8'))
        requests.seek(0)
        with subprocess.Popen(['git','cat-file','--batch'],cwd=root,stdin=requests,stdout=subprocess.PIPE) as process:
            try:
                hashes = {name:compare(process.stdout,name) for name in paths}
                if process.stdout.read(1) or process.wait():
                    raise ValueError('GitHub read-back did not return the requested blobs')
                return hashes
            except BaseException:
                process.kill()
                raise


def public_file_hashes(root, catalog, catalog_hash):
    files = {CATALOG:catalog_hash}
    packs = [(catalog['seed']['pack'],catalog['seed']['manifestSha256'])]
    for batch in catalog['batches']:
        name = batch['receipt']
        body = safe_path(root,name).read_bytes()
        if sha256(body).hexdigest()!=batch['receiptSha256']:
            raise ValueError('Public batch receipt changed during GitHub read-back: '+name)
        files[name] = batch['receiptSha256']
        packs.append((batch['pack'],json.loads(body)['packManifestSha256']))
    for pack, expected in packs:
        manifest = pack+'/manifest.json'
        body = safe_path(root,manifest).read_bytes()
        if sha256(body).hexdigest()!=expected:
            raise ValueError('Public evidence manifest changed during GitHub read-back: '+manifest)
        files[manifest] = expected
        files.update({pack+'/'+path:digest for path,digest in json.loads(body).items()})
    return files


def evidence_inventory_sha256(files):
    body = json.dumps(files, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return sha256(body).hexdigest()


def verify_readback_inventory(root, catalog, proof):
    if proof.get('readbackScope') != 'complete_evidence_chain':
        return
    files = public_file_hashes(root,catalog,proof['catalogSha256'])
    if len(files) != proof['filesReadBack'] or (
            'inventorySha256' in proof and evidence_inventory_sha256(files) != proof['inventorySha256']):
        raise ValueError('Public read-back inventory differs from the selected evidence chain')


def verify_public_readback(root, commit, live_spool, *, git_remote=None, clock_host=None):
    if not COMMIT.fullmatch(commit):
        raise ValueError('A full GitHub commit SHA is required')
    catalog_bytes = safe_path(root,CATALOG).read_bytes()
    catalog = json.loads(catalog_bytes)
    if live_spool is not None:
        from audit_observation_repository import audit

        audit(root,catalog,live_spool=live_spool)
    head = catalog['batches'][-1]
    receipt = read(safe_path(root, head['receipt']))
    catalog_hash = sha256(catalog_bytes).hexdigest()
    files = public_file_hashes(root,catalog,catalog_hash)
    paths = sorted(files)
    base = f'https://raw.githubusercontent.com/{GITHUB}/{commit}/{PREFIX}'

    def compare(name):
        with urlopen(base+quote(name), timeout=20) as response:
            value = response.read()
        if sha256(value).hexdigest()!=files[name]:
            raise ValueError('GitHub read-back differs: '+name)

    if git_remote is None:
        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(compare, paths))
        transport = {}
    else:
        transport = verify_fetched_objects(root,commit,paths,git_remote,expected_hashes=files)
    clock = readback_time(clock_host)
    if sha(root/CATALOG) != catalog_hash:
        raise ValueError('Local catalog advanced during read-back')
    if instant(clock['verifiedAt']) < instant(receipt['sealedAt']):
        raise ValueError('GitHub read-back time precedes the Ubuntu archive seal')
    return dict(schemaVersion=1, commit=commit,
                through=receipt['asOf'], catalogSha256=catalog_hash,
                manifestSha256=catalog['head']['manifestSha256'], batchCount=len(catalog['batches']),
                batchId=catalog['head']['batchId'], readbackScope='complete_evidence_chain',
                filesReadBack=len(paths), inventorySha256=evidence_inventory_sha256(files), **transport, **clock)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', required=True)
    parser.add_argument('--live-spool', type=Path, help='Also compare the Ubuntu export spool')
    parser.add_argument('--git-remote', help='Fetch the verified GitHub branch and compare its Git blobs')
    parser.add_argument('--recheck', action='store_true', help='Print a full verification without registering a new receipt')
    parser.add_argument('--clock-host', help='Sample a synchronized Ubuntu SSH clock after GitHub verification')
    args = parser.parse_args()
    project = Path(__file__).resolve().parents[1]
    raw = safe_path(project,CATALOG).read_bytes()
    digest = sha256(raw).hexdigest()
    original = safe_path(project,proof_path(digest))
    if not args.recheck and original.is_file():
        proof = read(original)
        if (proof['commit']!=args.commit or checked_readback(project,json.loads(raw),digest,
                                                             instant(proof['verifiedAt']))['status']!='verified'):
            parser.error('The existing catalog read-back does not match the requested commit')
    else:
        proof = verify_public_readback(project,args.commit,args.live_spool,git_remote=args.git_remote,
                                       clock_host=args.clock_host)
        if not args.recheck:
            create(project/proof_path(proof['catalogSha256']),proof)
    print(json.dumps(proof))

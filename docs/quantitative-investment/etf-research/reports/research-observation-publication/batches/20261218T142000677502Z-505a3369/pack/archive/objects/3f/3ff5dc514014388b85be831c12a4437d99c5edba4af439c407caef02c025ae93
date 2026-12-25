"""Incremental content-addressed archives; restore only into a new directory.

An archive captures evidence, not proof that an interrupted run is publishable.
No extraction of tar paths, symlinks, credentials or live destination overwrite.
"""
from contextlib import ExitStack
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
import gzip, hashlib, json, os, re, shutil, tempfile, zlib
from .publication import read, encoded, create, lock, sha, sync_dir, atomic

DYNAMIC = ('data/snapshots', 'reports/daily', 'reports/operations', 'reports/health',
           'reports/notice-reviews', 'reports/notice-decisions')
POINTERS = ('config/active_run.json', 'site/operation_status.json', 'site/health_status.json')
EXTENSIONS = {'.json', '.body', '.py', '.txt', '.md', '.csv', '.html', '.css', '.js', '.log', '.pdf', '.png', '.svg', '.headers'}
MIN_ARCHIVE_FREE_BYTES = 100 * 1024 * 1024

def safe_path(root, name):
    p = PurePosixPath(name)
    if not isinstance(name, str) or '\\' in name or ':' in name or p.is_absolute() or not p.parts or any(x in ('.', '..') for x in p.parts) or str(p) != name:
        raise ValueError('Unsafe archive path')
    root = Path(root).resolve(); target = root.joinpath(*p.parts)
    for part in [target, *target.parents]:
        if part == root: break
        if part.is_symlink(): raise ValueError('Archive symlinks are forbidden')
    if not target.resolve().is_relative_to(root): raise ValueError('Archive path escapes root')
    return target

def inventory(root):
    from .workbench_assets import WORKBENCH_MANIFEST, workbench_assets

    root = Path(root); names = set(read(root / 'config/archive_inventory.json')['files'])
    manifest = 'site/' + WORKBENCH_MANIFEST
    if safe_path(root, manifest).exists():
        names.add(manifest)
        names.update('site/' + name for name, _ in workbench_assets(root / 'site').values())
    for prefix in DYNAMIC:
        folder = safe_path(root, prefix)
        if not folder.exists(): continue
        for p in folder.rglob('*'):
            if p.is_symlink(): raise ValueError('Runtime evidence contains symlink')
            if not p.is_file(): continue
            rel = p.relative_to(root).as_posix()
            if '__pycache__' in p.parts or p.suffix == '.pyc': continue
            if any(x.startswith('.') for x in p.relative_to(folder).parts):
                raise ValueError('Unreviewed runtime file type: ' + rel)
            if p.suffix not in EXTENSIONS:
                # Only previously reviewed, sealed market inputs may use these opaque formats.
                manifest = p.parent / 'manifest.json'
                if (prefix != 'data/snapshots' or p.suffix not in {'.zip', '.jsonl'} or
                        rel not in names or not safe_path(root, manifest.relative_to(root).as_posix()).is_file() or
                        read(manifest).get(p.name) != sha(p)):
                    raise ValueError('Unreviewed runtime file type: ' + rel)
            names.add(rel)
    names.update(p for p in POINTERS if (root / p).exists())
    for name in names:
        if any(x in ('.env', '.git', '.ssh', '.runtime', '__pycache__') or x.startswith('.env.') for x in PurePosixPath(name).parts): raise ValueError('Private/cache path excluded')
        if not safe_path(root, name).is_file(): raise ValueError('Missing inventory file: ' + name)
    return sorted(names)

def object_path(store, value):
    if not re.fullmatch('[a-f0-9]{64}', value): raise ValueError('Invalid content digest')
    return safe_path(store, 'objects/' + value[:2] + '/' + value)

def publish_archive_bytes(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Commit the filename only after all bytes have reached the filesystem.
    fd, temporary = tempfile.mkstemp(prefix='.pending-', dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as stream:
            stream.write(body)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary,path)
    finally:
        os.unlink(temporary)
    sync_dir(path.parent)


def write_compressed_manifest(store, identity, body):
    path = safe_path(store, f'snapshots/{identity}.json.gz')
    publish_archive_bytes(path, gzip.compress(body, compresslevel=6, mtime=0))


def capture(root, store, names=None, *, compress_manifest=False):
    root, store = Path(root).resolve(), Path(store).resolve()
    if store.is_relative_to(root) or root.is_relative_to(store): raise ValueError('Archive store must be separate from project')
    store.mkdir(parents=True, exist_ok=True)
    with ExitStack() as stack:
        stack.enter_context(lock(store / 'archive.lock'))
        for name in ('scheduler', 'daily', 'review', 'health'):
            stack.enter_context(lock(root / '.runtime' / (name + '.lock')))
        automatic_inventory = names is None
        names = sorted(names if names is not None else inventory(root))
        entries = {}; new_objects = 0; new_bytes = 0
        for name in names:
            p = safe_path(root, name); body = p.read_bytes(); value = hashlib.sha256(body).hexdigest()
            obj = object_path(store, value); obj.parent.mkdir(parents=True, exist_ok=True)
            if obj.exists():
                if sha(obj) != value: raise ValueError('Existing archive object is corrupt')
            else:
                if shutil.disk_usage(store).free < len(body) + MIN_ARCHIVE_FREE_BYTES: raise ValueError('Insufficient archive free space')
                publish_archive_bytes(obj, body)
                new_objects += 1
                new_bytes += len(body)
            entries[name] = dict(sha256=value, bytes=len(body))
        # Guard concurrent/manual writers that do not participate in the locks.
        if any(sha(safe_path(root, name)) != e['sha256'] for name,e in entries.items()): raise ValueError('Source changed during archive')
        if automatic_inventory and names != inventory(root): raise ValueError('Inventory changed')
        snapshot = dict(schema_version=1, created_at_utc=datetime.now(timezone.utc).isoformat(), files=entries,
                        new_objects=new_objects, new_bytes=new_bytes, restores_only_to_new_directory=True)
        manifest = encoded(snapshot)
        identity = hashlib.sha256(manifest).hexdigest()
        if compress_manifest:
            write_compressed_manifest(store,identity,manifest)
        else:
            path = safe_path(store, f'snapshots/{identity}.json')
            create(path,snapshot)
            sync_dir(path.parent)
        result=dict(snapshot=identity, files=len(entries), new_objects=new_objects, new_bytes=new_bytes)
        atomic(root/'.runtime/archive_status.json',dict(result,finished_at_utc=datetime.now(timezone.utc).isoformat()))
        return result

def read_archive_manifest(store, identity):
    if not re.fullmatch('[a-f0-9]{64}', identity): raise ValueError('Invalid snapshot identity')
    path = safe_path(store, f'snapshots/{identity}.json')
    if not path.exists():
        path = safe_path(store, f'snapshots/{identity}.json.gz')
    raw = path.read_bytes()
    try:
        body = gzip.decompress(raw) if path.suffix == '.gz' else raw
    except (OSError, EOFError, zlib.error) as error:
        raise ValueError('Compressed archive manifest is unreadable') from error
    if hashlib.sha256(body).hexdigest() != identity: raise ValueError('Archive manifest changed')
    snapshot = json.loads(body)
    if snapshot.get('schema_version') != 1 or not snapshot.get('files'): raise ValueError('Invalid archive format')
    return path, raw, snapshot


def verify(store, identity):
    _, _, snapshot = read_archive_manifest(store, identity)
    verify_snapshot_files(store, snapshot, {})
    return snapshot


def verify_snapshot_files(store, snapshot, verified_sizes):
    validation_root = Path(store) / 'validation-root'
    for name, entry in snapshot['files'].items():
        safe_path(validation_root, name)
        digest = entry['sha256']
        if digest not in verified_sizes:
            obj = object_path(store, digest)
            actual_size = obj.stat().st_size
            if actual_size != entry['bytes'] or sha(obj) != digest:
                raise ValueError('Archive content mismatch: ' + name)
            verified_sizes[digest] = actual_size
        elif verified_sizes[digest] != entry['bytes']:
            raise ValueError('Archive content mismatch: ' + name)


def snapshot_delta(store, baseline, identity):
    _, _, before = read_archive_manifest(store, baseline)
    manifest, manifest_bytes, after = read_archive_manifest(store, identity)
    verified_sizes = {}
    verify_snapshot_files(store, before, verified_sizes)
    verify_snapshot_files(store, after, verified_sizes)
    if datetime.fromisoformat(before['created_at_utc']) > datetime.fromisoformat(after['created_at_utc']):
        raise ValueError('Baseline archive is newer than the compared snapshot')
    old, new = before['files'], after['files']
    changed = [name for name in new if new[name] != old.get(name)]
    added_paths = sum(name not in old for name in changed)
    previous_objects = {row['sha256']:row['bytes'] for row in old.values()}
    current_objects = {row['sha256']:row['bytes'] for row in new.values()}
    newly_referenced = current_objects.keys() - previous_objects.keys()
    no_longer_referenced = previous_objects.keys() - current_objects.keys()
    object_blocks = [getattr(object_path(store,digest).stat(),'st_blocks',None) for digest in newly_referenced]
    manifest_blocks = getattr(manifest.stat(),'st_blocks',None)
    scopes = {}
    for name in changed:
        parts = PurePosixPath(name).parts
        scope = '/'.join(parts[:2]) if parts[0] in ('data','reports') else parts[0]
        item = scopes.setdefault(scope,dict(paths=0,logical_bytes=0))
        item['paths'] += 1
        item['logical_bytes'] += new[name]['bytes']
    return dict(baseline=baseline,snapshot=identity,baseline_at=before['created_at_utc'],
                archived_at=after['created_at_utc'],baseline_files=len(old),snapshot_files=len(new),
                added_paths=added_paths,changed_existing_paths=len(changed)-added_paths,
                removed_paths=len(old.keys()-new.keys()),changed_path_logical_bytes=sum(new[name]['bytes'] for name in changed),
                newly_referenced_objects=len(newly_referenced),
                newly_referenced_object_bytes=sum(current_objects[digest] for digest in newly_referenced),
                newly_referenced_object_allocated_bytes=(sum(object_blocks)*512 if None not in object_blocks else None),
                no_longer_referenced_objects=len(no_longer_referenced),
                no_longer_referenced_object_bytes=sum(previous_objects[digest] for digest in no_longer_referenced),
                snapshot_manifest_bytes=len(manifest_bytes),
                snapshot_manifest_allocated_bytes=manifest_blocks*512 if manifest_blocks is not None else None,
                changed_paths_by_scope=dict(sorted(scopes.items())))


def mirror_destination(store, destination):
    store, destination = Path(store).resolve(), Path(destination)
    if destination.is_symlink():
        raise ValueError('Mirror store must not be a symlink')
    destination = destination.resolve()
    if (destination.is_relative_to(store) or store.is_relative_to(destination)
            or (destination.exists() and destination.samefile(store))):
        raise ValueError('Mirror store must be separate from source store')
    return store, destination


def existing_directory(path):
    while not path.exists():
        path = path.parent
    if not path.is_dir():
        raise ValueError('Archive destination has a parent that is not a directory')
    return path


def mirror_plan(store, identity, destination, snapshot, manifest, manifest_bytes):
    parent = existing_directory(destination)
    objects = {row['sha256']: row['bytes'] for row in snapshot['files'].values()}
    sealed = any(safe_path(destination, f'snapshots/{identity}{suffix}').exists()
                 for suffix in ('.json', '.json.gz'))
    missing, directories, sizes = {}, set(), []
    if sealed:
        verify(destination, identity)
    else:
        for digest, size in objects.items():
            target = object_path(destination, digest)
            if not target.exists():
                missing[digest] = size
            elif target.stat().st_size != size or sha(target) != digest:
                raise ValueError(f'Mirror object is corrupt: {digest}')
        targets = [object_path(destination, digest) for digest in missing]
        targets.append(safe_path(destination, f'snapshots/{manifest.name}'))
        sizes = [*missing.values(), len(manifest_bytes)]
        lock_path = safe_path(destination, 'archive.lock')
        if not lock_path.exists():
            targets.append(lock_path)
            sizes.append(0)
        for target in targets:
            directories.update(path for path in target.parents if not path.exists())

    capacity = target_capacity(parent)
    block = capacity['block_bytes']
    required = (sum((size+block-1)//block*block for size in sizes) + len(directories)*block
                if block else sum(sizes))
    inodes = len(sizes) + len(directories)
    available_inodes = capacity['available_inodes']
    reserve = 0 if sealed else MIN_ARCHIVE_FREE_BYTES
    plan = dict(snapshot=identity, archived_at=snapshot['created_at_utc'], verified_files=len(snapshot['files']),
                mirror_sealed=sealed, different_filesystem=store.stat().st_dev!=parent.stat().st_dev,
                missing_objects=len(missing), reused_objects=len(objects)-len(missing),
                missing_content_bytes=sum(missing.values()), required_bytes=required,
                required_inodes=inodes, reserved_free_bytes=reserve,
                fits_reported_bytes=required+reserve<=capacity['available_bytes'],
                fits_reported_inodes=None if available_inodes is None else inodes<=available_inodes,
                **capacity, writes_performed=0, activates_services=False)
    return plan, missing


def mirror_preflight(store, identity, destination):
    """Report the incremental space needed without writing to the mirror."""
    store, destination = mirror_destination(store, destination)
    snapshot = verify(store, identity)
    manifest, manifest_bytes, _ = read_archive_manifest(store, identity)
    plan, _ = mirror_plan(store, identity, destination, snapshot, manifest, manifest_bytes)
    return plan


def mirror_snapshot(store, identity, destination):
    """Replicate one verified snapshot into a separate content-addressed store."""
    store, destination = mirror_destination(store, destination)
    snapshot = verify(store, identity)
    manifest, manifest_bytes, _ = read_archive_manifest(store, identity)
    destination.mkdir(parents=True, exist_ok=True)
    with lock(safe_path(destination, 'archive.lock')):
        plan, missing = mirror_plan(store, identity, destination, snapshot, manifest, manifest_bytes)
        if plan['mirror_sealed']:
            return dict(snapshot=identity, verified_files=len(snapshot['files']), copied_objects=0,
                        copied_bytes=0, reused_objects=plan['reused_objects'],
                        manifest_written=False, activates_services=False)
        if not plan['fits_reported_bytes']:
            raise ValueError('Insufficient archive free space for mirror')
        if plan['fits_reported_inodes'] is False:
            raise ValueError('Insufficient archive free inodes for mirror')
        for digest, size in missing.items():
            body = object_path(store, digest).read_bytes()
            if len(body) != size or hashlib.sha256(body).hexdigest() != digest:
                raise ValueError(f'Source archive object changed during mirror: {digest}')
            target = object_path(destination, digest)
            publish_archive_bytes(target, body)
            if target.stat().st_size != size or sha(target) != digest:
                raise ValueError(f'Mirror object did not verify after copying: {digest}')

        publish_archive_bytes(safe_path(destination, f'snapshots/{manifest.name}'), manifest_bytes)
        verify(destination, identity)
        return dict(snapshot=identity, verified_files=len(snapshot['files']), copied_objects=len(missing),
                    copied_bytes=plan['missing_content_bytes'], reused_objects=plan['reused_objects'],
                    manifest_written=True, activates_services=False)


def restore_destination(store, destination):
    destination = Path(destination)
    if destination.exists() or destination.is_symlink(): raise ValueError('Restore destination must not exist')
    if destination.resolve().is_relative_to(Path(store).resolve()): raise ValueError('Cannot restore inside archive store')
    return destination


def target_capacity(parent):
    if not hasattr(os, 'statvfs'):
        return dict(available_bytes=shutil.disk_usage(parent).free, available_inodes=None, block_bytes=None)
    stats = os.statvfs(parent)
    block = stats.f_frsize or stats.f_bsize
    return dict(available_bytes=stats.f_bavail * block,
                available_inodes=stats.f_favail if stats.f_files else None, block_bytes=block)


def restore_preflight(store, identity, destination):
    """Verify the source and measure the proposed target without writing to it."""
    destination = restore_destination(store, destination).resolve()
    parent = existing_directory(destination)
    new_parents = len(destination.relative_to(parent).parts)
    snapshot = verify(store, identity)
    files = snapshot['files']
    directories = {child for name in files for child in PurePosixPath(name).parents if child.parts}
    capacity = target_capacity(parent)
    block = capacity['block_bytes']
    sizes = [row['bytes'] for row in files.values()]
    logical_bytes = sum(sizes)
    allocated = sum((size+block-1)//block*block for size in sizes) if block else None
    required_inodes = len(files)+len(directories)+new_parents
    available_inodes = capacity['available_inodes']
    return dict(snapshot=identity, archived_at=snapshot['created_at_utc'], verified_files=len(files),
                logical_bytes=logical_bytes, estimated_file_bytes=allocated, required_inodes=required_inodes,
                fits_reported_bytes=(logical_bytes if allocated is None else allocated)<=capacity['available_bytes'],
                fits_reported_inodes=None if available_inodes is None else required_inodes<=available_inodes,
                **capacity, writes_performed=0, activates_services=False)


def restore(store, identity, destination):
    destination = restore_destination(store, destination)
    plan = restore_preflight(store, identity, destination)
    if not plan['fits_reported_bytes']:
        raise ValueError('Insufficient free space for restore')
    if plan['fits_reported_inodes'] is False:
        raise ValueError('Insufficient free inodes for restore')
    _, _, snapshot = read_archive_manifest(store, identity)
    destination.mkdir(parents=True, exist_ok=False)
    for name,e in snapshot['files'].items():
        target = safe_path(destination, name); target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as f: f.write(object_path(store, e['sha256']).read_bytes()); f.flush(); os.fsync(f.fileno())
        if sha(target) != e['sha256']: raise ValueError('Restore verification failed')
    sync_dir(destination)
    return dict(snapshot=identity, verified_files=len(snapshot['files']), destination_was_new=True, activates_services=False)

def compare(store, identity, destination):
    snapshot = verify(store, identity); added=[]; conflicts=[]; same=0
    for name,e in snapshot['files'].items():
        p = safe_path(destination, name)
        if not p.exists(): added.append(name)
        elif sha(p) != e['sha256']: conflicts.append(name)
        else: same += 1
    return dict(added=added, conflicts=conflicts, identical=same, writes_performed=0)

"""Verify the exact Debian package set offline. Explicit --fetch permits public downloads only."""
import argparse
import hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen
from shutil import copyfileobj


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory', type=Path)
    p.add_argument('--fetch', action='store_true')
    args = p.parse_args()
    args.directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    packages = {}
    for line in Path(__file__).with_name('native.lock').read_text().splitlines():
        digest, size, path = line.split()
        name = Path(path).name
        if name in packages or not path.startswith('pool/main/') or not name.endswith('.deb'):
            raise ValueError('Unexpected package path')
        packages[name] = (digest, int(size), path)
    if any(f.name not in packages or f.is_symlink() for f in args.directory.iterdir()):
        raise ValueError('Use a directory with only the listed native packages')

    def check(name):
        dest = args.directory / name
        digest, size, path = packages[name]
        if args.fetch and not dest.exists():
            with urlopen('https://deb.debian.org/debian/' + path, timeout=180) as r:
                with dest.open('xb') as f:
                    copyfileobj(r, f)
        with dest.open('rb') as f:
            if dest.stat().st_size != size or hashlib.file_digest(f, 'sha256').hexdigest() != digest:
                raise ValueError('Package verification failed for ' + name)

    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(check, packages))
    print(f'Checked {len(packages)} packages')


if __name__ == '__main__':
    main()

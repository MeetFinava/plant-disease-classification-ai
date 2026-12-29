"""Fetch the three public datasets into ml/data (about 3 GB). Needs git.

ml/data is only needed for training; delete it afterwards to free the space.

PlantVillage  leaf photos on plain backgrounds, plus segmented versions
PlantDoc      field photos, used to measure real-world performance
Imagenette    everyday photos, used as backgrounds and "not a leaf" examples

Usage: python ml/download_data.py
"""

import os
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import urllib.request

from config import DATA

PLANTVILLAGE = "https://github.com/spMohanty/PlantVillage-Dataset.git"
PLANTDOC = "https://github.com/pratikkayal/PlantDoc-Dataset.git"
IMAGENETTE = "https://s3.amazonaws.com/fast-ai-imageclas/imagenette2-160.tgz"


def git(*args, cwd=None) -> bytes:
    return subprocess.run(["git", *args], cwd=cwd, check=True, stdout=subprocess.PIPE).stdout


def plantvillage():
    target = DATA / "pv"
    if not target.exists():
        git("clone", "--depth", "1", "--filter=blob:none", "--sparse", PLANTVILLAGE, str(target))
    git("sparse-checkout", "set", "raw/color", "raw/segmented", "leaf_grouping", cwd=target)


def plantdoc():
    """PlantDoc has file names Windows rejects, so copy blobs out one by one."""
    repo, target = DATA / "plantdoc-git", DATA / "plantdoc"
    if not repo.exists():
        git("clone", "--depth", "1", "--bare", PLANTDOC, str(repo))
    listing = git("ls-tree", "-r", "-z", "HEAD", cwd=repo).decode("utf-8", "replace")
    entries = [e.split("\t", 1) for e in listing.split("\0") if e]
    reader = subprocess.Popen(
        ["git", "cat-file", "--batch"], cwd=repo, stdin=subprocess.PIPE, stdout=subprocess.PIPE
    )
    for meta, path in entries:
        parts = path.split("/")
        if len(parts) != 3 or parts[0] not in ("train", "test"):
            continue
        sha = meta.split()[2]
        reader.stdin.write(f"{sha}\n".encode())
        reader.stdin.flush()
        size = int(reader.stdout.readline().split()[2])
        data = reader.stdout.read(size)
        reader.stdout.read(1)
        # The blob hash keeps names short and unique.
        suffix = re.search(r"\.(jpe?g|png)$", parts[2], re.IGNORECASE)
        folder = target / parts[0] / parts[1]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{sha[:16]}{suffix.group(0).lower() if suffix else '.jpg'}").write_bytes(data)
    reader.stdin.close()
    reader.wait()
    hook = "onexc" if sys.version_info >= (3, 12) else "onerror"
    shutil.rmtree(repo, **{hook: remove_readonly})


def remove_readonly(function, path, _error):
    """git marks its files read-only, which stops Windows from deleting them."""
    os.chmod(path, stat.S_IWRITE)
    function(path)


def imagenette():
    target = DATA / "imagenette"
    if (target / "imagenette2-160").exists():
        return
    archive = DATA / "imagenette2-160.tgz"
    if not archive.exists():
        urllib.request.urlretrieve(IMAGENETTE, archive)
    target.mkdir(exist_ok=True)
    with tarfile.open(archive) as tar:
        tar.extractall(target, filter="data")


if __name__ == "__main__":
    DATA.mkdir(parents=True, exist_ok=True)
    for step in (plantvillage, plantdoc, imagenette):
        print(f"fetching {step.__name__} ...", flush=True)
        step()
    print("done")

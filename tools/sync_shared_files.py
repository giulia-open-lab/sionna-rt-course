#!/usr/bin/env python3
"""Keep identical the copies of the files that several notebook folders need.

Each folder of notebooks/ is shared alone with the students (lab2-session, lab3-session), so it
holds its own copy of the helpers and of the reference notebook. Edit the first copy listed in
SHARED, then run, from the root of the public repository:

    python tools/sync_shared_files.py           # copy it over the other copies
    python tools/sync_shared_files.py --check   # only list the copies that differ (exit code 1)

Only the Python standard library is used.
"""
import argparse
import filecmp
import shutil
import sys
from pathlib import Path

NOTEBOOKS = Path(__file__).resolve().parent.parent / "notebooks"
SHARED = {   # file: the folder of the copy to edit, then the folders of the other copies
    "lab_helpers.py": ["lab2-session", "lab3-session", "others"],
    "lab3_helpers.py": ["lab3-session", "others"],
    "03_reference.ipynb": ["lab3-session", "others"],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="only list the copies that differ")
    args = parser.parse_args()
    different = []
    for name, (first, *others) in SHARED.items():
        source = NOTEBOOKS / first / name
        for folder in others:
            copy = NOTEBOOKS / folder / name
            if copy.exists() and filecmp.cmp(source, copy, shallow=False):
                continue
            different.append(copy)
            if not args.check:
                shutil.copyfile(source, copy)
    verb = "differ from the first copy" if args.check else "updated"
    print(f"{len(different)} copies {verb}" + "".join(f"\n  {p.relative_to(NOTEBOOKS)}" for p in different))
    sys.exit(1 if args.check and different else 0)


if __name__ == "__main__":
    main()

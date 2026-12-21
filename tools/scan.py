"""Privacy scan for the public Design Process Tool repo (WP0, 2026-12-17).

Finds text that must not be published: the Windows account name, the practice's
name, real reviewer names (read at run time from the local, gitignored
_private/Reviewer-Key.md, so the names never live in this script), and private
claude.ai artifact links.

Usage:
  python tools/scan.py                 # scan files tracked by git in this repo
  python tools/scan.py <folder> ...    # scan every text file under the folder(s)
  python tools/scan.py --list          # also print each hit's line

Exit code 0 = clean, 1 = hits found. Output names hits by label only
(e.g. "reviewer:Mentor"), never by the matched name.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = ROOT / "_private" / "Reviewer-Key.md"
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".rfa", ".rvt", ".3dm", ".dwg",
            ".skill", ".zip", ".blend", ".npz", ".npy", ".ico", ".woff", ".woff2", ".ttf", ".pyc"}
MAX_BYTES = 5_000_000


def patterns():
    pats = [
        ("account-name", re.compile(r"bhackman", re.I)),
        # case-sensitive: lowercase "dialog" is an ordinary word (dialog box)
        ("practice-name", re.compile(r"\bDIALOG\b|\bDialog Design\b")),
        ("practice-domain", re.compile(r"dialogdesign\.ca", re.I)),
        ("claude-artifact-link", re.compile(r"claude\.ai/(?:[\w-]+/)*artifacts?/", re.I)),
        # any machine's user folder, except the <user> placeholder and Public
        ("user-path", re.compile(r"Users[\\/]+(?!<user>|Public\b)[A-Za-z][\w.-]*[\\/]", re.I)),
    ]
    if KEY.exists():
        for line in KEY.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2 and cells[0] and not set(cells[0]) <= set("-: ") \
                    and cells[0] != "Label in repo":
                name = cells[1]
                if name and name.lower() not in {"real name", "not named"}:
                    pats.append((f"reviewer:{cells[0]}",
                                 re.compile(r"\b" + re.escape(name) + r"\b")))
    else:
        print("WARNING: _private/Reviewer-Key.md not found; reviewer names not scanned.")
    return pats


def files_to_scan(args):
    if args:
        for a in args:
            p = Path(a)
            yield from (f for f in p.rglob("*") if f.is_file() and ".git" not in f.parts)
    else:
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"],
                             capture_output=True, check=True).stdout.decode("utf-8")
        for rel in filter(None, out.split("\0")):
            yield ROOT / rel


def main():
    listing = "--list" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pats = patterns()
    hits = {}
    for f in files_to_scan(args):
        if f.resolve() == Path(__file__).resolve():
            continue  # this script names the patterns it looks for
        if f.suffix.lower() in SKIP_EXT or not f.exists() or f.stat().st_size > MAX_BYTES:
            continue
        try:
            text = f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for label, rx in pats:
                if rx.search(line):
                    hits.setdefault(f, []).append((label, n, line.strip()[:120]))
    total = sum(len(v) for v in hits.values())
    by_label = {}
    for v in hits.values():
        for label, _, _ in v:
            by_label[label] = by_label.get(label, 0) + 1
    print(f"{len(hits)} files, {total} hits")
    for label, c in sorted(by_label.items()):
        print(f"  {label}: {c}")
    for f, v in sorted(hits.items()):
        try:
            rel = f.relative_to(ROOT)
        except ValueError:
            rel = f
        labels = sorted({h[0] for h in v})
        print(f"- {rel}  ({len(v)}: {', '.join(labels)})")
        if listing:
            for label, n, _ in v:
                print(f"    line {n}: {label}")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())

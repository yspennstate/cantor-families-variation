"""Check the distribution and reproduce the five finite experiments locally."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


PROGRAMS = ("envelope", "schedules", "blocks", "colouring", "shifts")
ROOT = Path(__file__).resolve().parent


def required_files():
    docs = {"README.md", "AUDIT.md", "cantor.tex", "cantor.pdf", "verify.py"}
    editions = {f"editions/{v}/{name}" for v in ("v2", "v3")
                for name in ("README.md", "cantor.tex", "cantor.pdf", "cantor.notation.json")}
    return docs | editions | {p+".py" for p in PROGRAMS} | {
        "outputs/"+p+".txt" for p in PROGRAMS
    }


def check_hashes():
    expected = required_files()
    manifest = (ROOT/"SHA256SUMS").read_text(encoding="ascii")
    for line in manifest.splitlines():
        digest, _, name = line.partition("  ")
        if name not in expected:
            raise ValueError("Unexpected or duplicate entry " + repr(name))
        expected.remove(name)
        path = ROOT/name
        if path.is_symlink() or not path.is_file() or path.resolve() != path:
            raise ValueError("Distribution file missing or redirected " + name)
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError("File differs from manifest " + name)
    if expected:
        raise ValueError("Unlisted files " + repr(sorted(expected)))
    print("Verified", len(required_files()), "file digests", flush=True)


def check_experiments():
    for p in PROGRAMS:
        ref = (ROOT/"outputs"/(p+".txt")).read_text(encoding="ascii")
        run = subprocess.run([sys.executable, "-I", "-B", p+".py"],
                             check=True, cwd=ROOT, stdout=subprocess.PIPE,
                             text=True, encoding="ascii")
        if run.stdout != ref:
            raise ValueError(p + " output differs")
        print(p, "matched", flush=True)


if __name__ == "__main__":
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or later with assertions enabled.")
    check_hashes()
    check_experiments()

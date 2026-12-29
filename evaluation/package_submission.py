"""Build the S8 submission from the verified snapshot and file guide."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import subprocess
import sys

here = Path(__file__).resolve().parent
root = here.parent
source = root / "submission"
dest = Path(sys.argv[1]).resolve()
if dest == source or source in dest.parents:
    raise ValueError("Choose an output directory outside the frozen submission")
subprocess.run([sys.executable, "-B", here / "runs/release02/verify.py"], cwd=root, check=True)
files = {p.relative_to(source).as_posix(): p.read_bytes()
         for p in sorted(source.rglob("*")) if p.is_file()}
section = (here / "file-guide.md").read_bytes() + b"\n"
anchor = b"## Q1. Design Philosophy"
assert files["report.md"].count(anchor) == 1 and len(files) == 10
files["report.md"] = files["report.md"].replace(anchor, section + anchor, 1)
dest.mkdir(parents=True, exist_ok=True)
(dest / "report.md").write_bytes(files["report.md"])
archive = dest / "jubensha-S8-complete.zip"
with ZipFile(archive, "w", ZIP_DEFLATED) as output:
    for name, content in files.items():
        output.writestr(name, content)
with ZipFile(archive) as check:
    assert check.testzip() is None and check.namelist() == list(files)
    for name in files:
        data = check.read(name)
        if name == "report.md":
            assert data == (dest / name).read_bytes() and data.count(section) == 1
            data = data.replace(section, b"", 1)
        assert data == (source / name).read_bytes()
print(archive)

"""Copies an outline page to the channel's Google Drive (H:). Never overwrites a different file, compares checksums.

python tools/outline/to_drive.py <account H: must belong to> <folder, for example ep-009-trade/outline-v1> <artifact link> <shortcut name> <file=name on Drive> ...
The account is the channel's one in the global rules. Afterwards wait until drive_link.py gives a real link.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
account, folder, link, shortcut, *jobs = sys.argv[1:]
label = subprocess.run(["powershell.exe", "-NoProfile", "-Command", "([System.IO.DriveInfo]'H:').VolumeLabel"], capture_output=True, text=True).stdout.strip()
assert "@" in account and label.startswith(account), f"H: belongs to {label!r}"
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
folder = pathlib.Path("H:/My Drive/Story of Everything") / folder
folder.mkdir(parents=True, exist_ok=True)
for job in jobs:
    src, name = job.rsplit("=", 1)
    dst = folder / name
    if dst.exists():
        assert sha(dst) == sha(src), f"a different file is there already: {dst}"
        print("already there", dst)
        continue
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    assert sha(dst) == sha(src), dst
    print("copied", dst, dst.stat().st_size)
url = folder / f"{shortcut}.url"
if not url.exists():
    url.write_bytes(f"[InternetShortcut]\r\nURL={link}\r\n".encode())
    print("made", url)

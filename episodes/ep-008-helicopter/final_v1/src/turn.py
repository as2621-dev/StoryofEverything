"""python -X utf8 turn.py gpu|render "what, how long" command ...     Waits for one of the two locks that all sessions on this PC share (E:/Youtube/_gpu_lock, _render_lock), runs the command and gives the lock back.
The same rules as lock.sh: a lock is one folder with who.txt in it; it is removed only while it still carries our own line. It looks 20 times a second, so a short job that has waited long is not passed over."""
import os, pathlib, subprocess, sys, time
kind, what, cmd = sys.argv[1], sys.argv[2], sys.argv[3:]; assert kind in ("gpu", "render") and cmd; L = pathlib.Path(f"E:/Youtube/_{kind}_lock"); ME = f"The Helicopter {os.getpid()}"; t0 = time.time()
while True:
    try: L.mkdir(); break
    except (FileExistsError, PermissionError): time.sleep(0.05)
(L / "who.txt").write_text(f"{ME}, {what}, {time.strftime('%a %b %d %H:%M:%S %Y')}\n", encoding="utf-8"); print(f"our turn at {time.strftime('%H:%M:%S')} after {(time.time() - t0) / 60:.0f} minutes", flush=True)
try: r = subprocess.run(cmd).returncode
finally:
    if (L / "who.txt").exists() and (L / "who.txt").read_text(encoding="utf-8").startswith(ME + ","): (L / "who.txt").unlink(); L.rmdir()
print(f"exit {r}, given back at {time.strftime('%H:%M:%S')}", flush=True); sys.exit(r)

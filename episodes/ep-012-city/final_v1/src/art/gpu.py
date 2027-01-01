"""python -X utf8 gpu.py "what" command ...: the same as gpu.sh (the shared graphics card, E:/Youtube/_gpu_lock, one job at a time for all sessions), but it looks twenty times a second.
The lock is only removed when it is still ours. KEEP=1 in the environment: take over a lock that already says The City. POLITE=8: only take it after it was free for 8 s. AFTER="name": that session goes first.
LOCK=E:/Youtube/_render_lock: the lock for rendering instead of the card."""
import atexit, os, pathlib, subprocess, sys, time
L = pathlib.Path(os.environ.get("LOCK") or "E:/Youtube/_gpu_lock"); W = L / "who.txt"; me = f"The City {os.getpid()}"; what = sys.argv[1]
def mine():
    try: return me in W.read_text(encoding="utf-8", errors="replace")
    except OSError: return False
def free():
    if mine(): W.unlink(); L.rmdir()
def take(): W.write_text(f"{me}: {what}, {time.strftime('%a %b %d %H:%M:%S')}\n", encoding="utf-8")
atexit.register(free)
if os.environ.get("KEEP") and W.exists() and "The City" in W.read_text(encoding="utf-8", errors="replace"): take()
else:
    after, seen, t0 = os.environ.get("AFTER"), False, time.time()  # AFTER="The Sleep": first wait until that session has had the card once and has given it back (45 minutes at most)
    while after and time.time() - t0 < 2700:
        try: now = after in W.read_text(encoding="utf-8", errors="replace")
        except OSError: now = False
        if seen and not now: break
        seen = seen or now; time.sleep(.2)
    polite, since = float(os.environ.get("POLITE", 0)), None  # seconds the card has to be free before we take it: after a turn of our own the others go first
    while True:
        if polite:
            if L.exists(): since = None; time.sleep(.05); continue
            since = since or time.time()
            if time.time() - since < polite: time.sleep(.05); continue
        try: L.mkdir()
        except OSError: time.sleep(.05); continue
        take(); time.sleep(3)
        if mine(): break
print("lock at", time.strftime("%H:%M:%S"), flush=True); r = subprocess.run(sys.argv[2:]).returncode; print("exit", r, "at", time.strftime("%H:%M:%S"), flush=True)

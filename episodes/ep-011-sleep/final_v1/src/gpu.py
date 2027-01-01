"""python -X utf8 gpu.py "what" command ...: one job on the shared graphics card (E:/Youtube/_gpu_lock, one job at a time for all sessions). The same as gpu.sh, but it looks twenty times a second
(the model: ep-012-city/build_r1/art/gpu.py). The lock is only removed when it is still ours. POLITE=8 in the environment: only take it after it was free for 8 s, so that the others go first."""
import atexit, os, pathlib, subprocess, sys, time
L = pathlib.Path("E:/Youtube/_gpu_lock"); W = L / "who.txt"; me = f"The Sleep {os.getpid()}"; what = sys.argv[1]; polite, since = float(os.environ.get("POLITE", 0)), None


def mine():
    try: return me in W.read_text(encoding="utf-8", errors="replace")
    except OSError: return False


def free():
    if mine(): W.unlink(); L.rmdir()


atexit.register(free)
while True:
    if polite:
        if L.exists(): since = None; time.sleep(.05); continue
        since = since or time.time()
        if time.time() - since < polite: time.sleep(.05); continue
    try: L.mkdir()
    except OSError: time.sleep(.05); continue
    W.write_text(f"{me}: {what}, {time.strftime('%a %b %d %H:%M:%S')}\n", encoding="utf-8"); time.sleep(2)
    if mine(): break
print("card at", time.strftime("%H:%M:%S"), flush=True); r = subprocess.run(sys.argv[2:]).returncode; print("card free, exit", r, "at", time.strftime("%H:%M:%S"), flush=True); sys.exit(r)

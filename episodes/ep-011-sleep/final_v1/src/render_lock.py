"""Groups of parts, each group in one turn behind the render lock all film sessions use (E:/Youtube/_render_lock):  python -X utf8 render_lock.py "c5 c3" "c1 c0 c2" ...
The same as render_lock.sh, but it looks twenty times a second (the other sessions do, too). After a turn it leaves the lock free for 60 s, so that the others get theirs.
HyperFrames has a lock of its own for the whole PC (~/.cache/hyperframes/locks), so a turn can take longer than its renders."""
import atexit, os, pathlib, subprocess, sys, time
L = pathlib.Path("E:/Youtube/_render_lock"); W = L / "who.txt"; me = f"The Sleep {os.getpid()}"; os.chdir(pathlib.Path(__file__).resolve().parent)


def mine():
    try: return me in W.read_text(encoding="utf-8", errors="replace")
    except OSError: return False


def free():
    if mine(): W.unlink(); L.rmdir()


atexit.register(free)
for n, g in enumerate(sys.argv[1:]):
    if n: time.sleep(60)
    while True:
        try: L.mkdir()
        except OSError: time.sleep(.05); continue
        W.write_text(f"{me}: ep-011, {g}, one turn, {time.strftime('%a %b %d %H:%M:%S %Y')}\n", encoding="utf-8"); time.sleep(1)
        if mine(): break
    print("turn for", g, "at", time.strftime("%H:%M:%S"), flush=True); subprocess.run(["bash", "render_all.sh", *g.split()]); free()
print("all turns done at", time.strftime("%H:%M:%S"), flush=True)

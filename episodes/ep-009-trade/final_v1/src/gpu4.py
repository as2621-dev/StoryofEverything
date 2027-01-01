"""One job on the shared graphics card: python -X utf8 gpu4.py NEED_MB "what" command args...
Same lock and same manners as gpu3.sh, but it looks twenty times a second without starting a program each time, so a job that has waited for hours is not overtaken again and again.
The lock is given back in every case, and only if the note in it is our own.
The picture model also needs about 18 GB of the PC's own memory while it loads (on 31 December it crashed without that): COMMIT_GB, default 0, is waited for too,
and a job that crashes goes back into the queue, five times at most."""
import ctypes, datetime, os, subprocess, sys, time
L = "E:/Youtube/_gpu_lock"; NEED, WHAT, CMD = int(sys.argv[1]), sys.argv[2], sys.argv[3:]; ME = f"The Trade {os.getpid()}: "
GB = float(os.environ.get("COMMIT_GB", 0))
now = lambda f="%H:%M:%S": datetime.datetime.now().strftime(f)


def mine():
    try: return open(L + "/who.txt", encoding="utf-8", errors="replace").read().startswith(ME)
    except OSError: return False


def free():
    if mine(): os.remove(L + "/who.txt"); os.rmdir(L)


class Mem(ctypes.Structure): _fields_ = [("len", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in "tp ap tc ac tv av aev".split()]


def commit():
    m = Mem(); m.len = ctypes.sizeof(m); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return m.ac / 2 ** 30


def room():
    if commit() < GB: return False
    r = subprocess.run(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout.split()
    return bool(r) and int(r[0]) >= NEED


r = 1
try:
    for turn in range(6):
        while True:
            while True:
                try: os.mkdir(L); break
                except OSError: time.sleep(.05)
            with open(L + "/who.txt", "w", encoding="utf-8") as f: f.write(f"{ME}{WHAT}, {now('%a %b %d %H:%M:%S %Y')}\n")
            time.sleep(1.5); ok = False
            if mine():  # nobody took the folder at the same moment
                for _ in range(30):
                    if room(): ok = True; break
                    time.sleep(2)
            if ok: break
            print("no room at", now(), f"{commit():.1f} GB of memory left", flush=True); free(); time.sleep(10)
        print("card at", now(), f"{commit():.1f} GB of memory left", flush=True); r = subprocess.run(CMD).returncode; print("exit", r, "at", now(), flush=True); free()
        if r == 0: break
        time.sleep(15)
finally: free()
sys.exit(r)

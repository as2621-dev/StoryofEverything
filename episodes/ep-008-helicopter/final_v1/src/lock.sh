# source lock.sh; take_lock render|gpu ["what and how long"]; ...; free_lock render|gpu     The locks that all sessions on this PC share: one render, one job on the graphics card at a time. A lock is removed only while it still carries our own line (agreed with The City, 2026-12-31).
ME="The Helicopter $$"
take_lock() { until mkdir "E:/Youtube/_$1_lock" 2>/dev/null; do sleep 0.5; done; echo "$ME, ${2:+$2, }$(date)" > "E:/Youtube/_$1_lock/who.txt"; }
free_lock() { grep -q "^$ME," "E:/Youtube/_$1_lock/who.txt" 2>/dev/null && rm -f "E:/Youtube/_$1_lock/who.txt" && rmdir "E:/Youtube/_$1_lock"; return 0; }

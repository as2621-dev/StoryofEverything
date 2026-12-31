#!/usr/bin/env bash
# bash after.sh <word> "what" command ...: let another session have its turn on the card first (its name in the lock contains <word>), at most 75 minutes, then join the line with gpu.sh
w=$1; shift; e=$(( $(date +%s) + 4500 )); until grep -qi "$w" /e/Youtube/_gpu_lock/who.txt 2>/dev/null || [ $(date +%s) -gt $e ]; do sleep 2; done; echo "$w has had its turn at $(date +%H:%M:%S)"; exec bash "$(dirname "$0")/gpu.sh" "$@"

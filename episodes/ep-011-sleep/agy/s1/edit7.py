"""draft_6.md -> draft_7.md: three small wording edits, one paragraph split, and the closing line. Run from agy/s1. Used once."""
import pathlib

t = pathlib.Path("draft_6.md").read_text("utf-8")


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)


swap("If you looked out of a window in your dream", "If you looked out a window in your dream")
swap("that was two. He was right. And he was still asleep.", "that was two. Correct. And he was still asleep.")
swap("had to do the same. His wife and their three children did it with him, for a month.",
     "had to do the same.\n\nHis wife and their three children did it with him, for a month.")
assert "## 6d" not in t
t = t.rstrip("\n") + """

## 6d The channel

This is Story of Everything Interesting. We tell stories like this twice a week, so please follow us and subscribe for more.
"""
pathlib.Path("draft_7.md").write_text(t, "utf-8", newline="\n")
print("draft_7.md written")

"""Validate non-overlapping chapter intervals and export WebVTT to stdout."""
import json
import sys
from pathlib import Path

def timestamp(ms):
    seconds, millis = divmod(ms, 1000)
    minutes, sec = divmod(seconds, 60)
    h, m = divmod(minutes, 60)
    return f"{h:02}:{m:02}:{sec:02}.{millis:03}"

def render(data):
    end = 0
    cues = ["WEBVTT"]
    duration = data["duration_ms"]
    if type(duration) is not int or not data["chapters"]:
        raise ValueError("integer duration and chapters required")
    for i, row in enumerate(data["chapters"], 1):
        a, b, title = row["start_ms"], row["end_ms"], row["title"].strip()
        if type(a) is not int or type(b) is not int or not end <= a < b <= duration:
            raise ValueError(f"invalid time range at chapter {i}")
        if not title or len(title.splitlines()) != 1 or "-->" in title:
            raise ValueError(f"invalid title at chapter {i}")
        cues.append(f"{timestamp(a)} --> {timestamp(b)}\n{title}")
        end = b
    return "\n\n".join(cues)

if __name__ == "__main__":
    print(render(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))

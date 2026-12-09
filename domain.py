"""Locate the earliest uninterrupted appointment window shared by all attendees."""


def decide(d):
    start, end = d["window"]
    for a, b in sorted(d["busy"]):
        if b <= start or a >= end:
            continue
        if a - start >= d["duration"]:
            break
        start = max(start, b)
    if start + d["duration"] <= end:
        return {"minutes_after_midnight": [start, start + d["duration"]]}
    return {"request": "Extend the search window or shorten the meeting."}

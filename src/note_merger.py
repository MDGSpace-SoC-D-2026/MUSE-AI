# checks the midi number and merges the same notes across consecutive time stamps witbh their time stamps
def merge_notes(frames):
    notes = []
    time_interval = frames[1][0] - frames[0][0]
    current = None
    start = 0

    for time, note in frames:
        if note != current:
            if current is not None:
                notes.append((current, start, time))
            current = note
            start = time
    if current is not None:
        notes.append((current, start, time+time_interval))

    return notes
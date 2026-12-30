# Compares the loudness with the threshold
def detect_bins(frame, threshold):
    if(max(frame) == 0):
        return list(range(len(frame)))

    cutoff = max(frame) * threshold
    result = []
    for i in range(len(frame)):
        if frame[i] >= cutoff:
            result.append(i)
    
    return result
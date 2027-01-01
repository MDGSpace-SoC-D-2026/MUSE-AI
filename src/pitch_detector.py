import numpy as np
from src.midi_converter import bin_to_midi

# Compares the loudness with the threshold
def detect_bins(frame, threshold):
    if(max(frame) == 0):
        return []

    cutoff = max(frame) * threshold
    result = []
    for i in range(len(frame)):
        if frame[i] >= cutoff:
            result.append(i)
    
    return result

def strongest_bin(frame):
    if(max(frame) == 0):
        return None
    
    return int(np.argmax(frame))

def detect_notes(mags, times, min_midi=24):
    ans = []

    for i in range(mags.shape[1]):
        s_bin = strongest_bin(mags[:, i])
        
        if s_bin is None:
            note = None
        else:
            note = bin_to_midi(s_bin, min_midi=min_midi)
        
        ans.append((times[i], note))
    
    return ans
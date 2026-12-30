from src.midi_converter import bin_to_midi
import numpy as np

def frame_to_chroma(frame, min_midi=24):
    result = [0] * 12

    for i in range(len(frame)):
        midi_num = bin_to_midi(i, min_midi) #apply so that we can understand where does the bin 0 start from, i.e. MIDI24 OR MIDI28 or anything else
        bucket = midi_num%12
        result[bucket] += frame[i]
    
    return result

def extract_chroma(mags, min_midi=24):
    frames = mags.shape[1]
    result = np.zeros((12, frames))

    for i in range(frames):
        result[:, i] = frame_to_chroma(mags[:, i], min_midi=min_midi)
    
    return result
from src.midi_converter import bin_to_midi

def frame_to_chroma(frame, min_midi=24):
    result = [0] * 12

    for i in range(len(frame)):
        midi_num = bin_to_midi(i, min_midi) #apply so that we can understand where does the bin 0 start from, i.e. MIDI24 OR MIDI28 or anything else
        bucket = midi_num%12
        result[bucket] += frame[i]
    
    return result
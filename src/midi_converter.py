notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

# Each CQT bin is a semitone, midi_num = lowest note of the whole CQT + bin_num
def bin_to_midi(bin_num, min_midi=24):
    return bin_num + min_midi

# Midi num mod 12 gives the note
def midi_to_pitch_class(midi_num):
    return notes[midi_num%12]

# Midi num to frequency
def midi_to_frequency(midi_num):
    return 440 * (2**((midi_num-69)/12))
from src.chroma_extractor import frame_to_chroma, extract_chroma
import numpy as np

# Enables to extract the notes at spaced time intervals by giving there MIDI value
def test_frame_to_chroma():
    frame = [0] * 24
    frame[0] = 1.0 #C
    frame[12] = 0.5 #C
    frame[4] = 0.8 #E

    chroma = frame_to_chroma(frame)
    assert chroma[0] == 1.5
    assert chroma[4] == 0.8
    assert chroma[7] == 0   

def test_extract_chroma():
    mags = np.zeros((84,3))
    mags[0, 0] = 1.0
    mags[4, 2] = 0.8
    chroma = extract_chroma(mags)
    assert chroma[0, 0] == 1.0
    assert chroma[4, 2] == 0.8
    assert len(chroma) == 12
    assert chroma.shape[1] == 3
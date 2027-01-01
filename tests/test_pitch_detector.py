from src.pitch_detector import detect_bins, strongest_bin, detect_notes
import numpy as np

def test_detect_bins():
    frame = [0.1, 0.9, 0.2, 0.6]
    assert detect_bins(frame, 0.5) == [1,3]
    frame = [0, 0, 0]
    assert detect_bins(frame, 0.5) == []

def test_strongest_bin():
    test1 = [0.1, 0.9, 0.2]
    test2 = [0, 0, 0]
    assert strongest_bin(test1) == 1
    assert strongest_bin(test2) == None
    assert strongest_bin(np.array(test1)) == 1

def test_detect_notes():
    mags = np.zeros((84, 3))
    times = [0.0, 0.1, 0.2]
    mags[45, 0] = 1.0
    mags[45, 1] = 1.0

    assert detect_notes(mags, times) == [(0.0, 69), (0.1, 69), (0.2, None)]
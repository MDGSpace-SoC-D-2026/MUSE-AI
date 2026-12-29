from src.pitch_detector import detect_bins

def test_detect_bins():
    frame = [0.1, 0.9, 0.2, 0.6]
    assert detect_bins(frame, 0.5) == [1,3]
    frame = [0, 0, 0]
    assert detect_bins(frame, 0.5) == [0,1,2]